"""Episode 18: the search. An avalanche, a search party in the dark, one person missing, and he digs all night like everybody else. It is him. His own beacon is still on send, so every other beacon points at him.
The viewer knows it from the first minute and so does the dog; he never does. In the picture he is gold, because it was taken by day. When the sun hits his face he looks like his picture again, and they find him.
The last line leaves him out of it: "You never do find out who it was." The flash of the group photo is as white as the snow that starts the film."""
import sys
from assets_search import *
from assets_moose import from_behind
from assets_cave import soundword

PLAN = [('hook', .06, .20), ('call', .05, .20), ('party', .05, .22), ('title', .05, .46), ('fast', .05, .28), ('rule', .05, .25), ('zero', .05, .46), ('yell', .05, .04), ('hello', .04, .30), ('alive', .05, .46), ('dog', .05, .55), ('photo', .05, .34), ('love', .05, .42), ('sun', .05, 1.30), ('found', .05, .12), ('hug', .05, .26), ('end', .05, 1.30)]
L, TOTAL = timeline('ep18', PLAN)
CH = caption_chunks(L); SAY['boss'] = rgb('FFB36B')
hook, call, party, title, fast, rule, zero, yell, hello, alive, dog, photo, love, sun, found, hug, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and ch['t0'] > hook.at(10) - .10: ch['col'] = EMBER
CH = [ch for ch in CH if ch['key'] not in ('title', 'hello')]      # those words are in the picture
SPAT = call.at(11)                             # out he comes
BARK = dog.words[14][2] + .02                  # the pause after "barks" belongs to the dog
GOLD = sun.at(7)                               # the light reaches his face
MATCH = sun.t1 + .42                           # and somebody looks at the picture again
FLASH = TOTAL - .16
M0, M1 = 1072, 1910      # 5:52 PM; 7:50 AM, sunrise at Alta, Utah, on Jan 1
CLOCK = clock([(0, 1072), (call.t1, 1073), (party.t0, 1088), (title.t0, 1096), (fast.t0, 1100), (rule.t1, 1112), (zero.t0, 1130), (zero.t1, 1205), (yell.t0, 1236), (alive.t1, 1240), (dog.t0 - .02, 1262), (dog.t0 + .32, 1440), (dog.t1 + .4, 1446), (photo.t0 - .02, 1452), (photo.t0 + .32, 1620), (photo.t1, 1624), (love.t0, 1632), (love.t1, 1806), (sun.t0 - .06, 1860), (sun.t0 + .20, 1910), (TOTAL, 1916)])

def swing(t, sp=1.0, ph=0.0): return math.sin(t * sp + ph)
def flakes18(c, t, a=.75, wind=.5, near=False): snow(c, t, wind, .8, a, (0, 1, 2) if near else (0, 1), 1.0)
def dark18(c, a=.30, holes=()):
    """A little night over everything, with holes where there are lamps. holes: (x, y, r)."""
    c.push_group(); c.set_source_rgba(.02, .03, .14, a); c.paint(); c.set_operator(cairo.OPERATOR_DEST_OUT)
    for x, y, r in holes: g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, 0, 0, 0, 1); g.add_color_stop_rgba(.5, 0, 0, 0, .8); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint()

# ---------------- 5:52 PM ----------------
def s_wave(c, t, u, d):
    """Here it comes."""
    k = clamp(u / d); b = k ** 1.8; w = u * 19; hop = 26 * abs(math.sin(w)); over = ease(ramp(k, .72, 1.0))
    with Cam(c, 1.02 + .07 * ease(k), 540, 900, 9 * noise(t * 13), 9 * noise(t * 11, 2)):
        mount18(c, 'dusk'); wave18(c, t + .35, lerp(1150, 1500, b), lerp(800, 1560, b), lerp(1560, 2500, b), R0=lerp(140, 270, b), speed=.80); [flying18(c, t * (1 if i % 2 else -1), i, x + (x - 540) * .5 * b, y - 130 * b + 26 * math.sin(t * 6 + i), q * (1 + .5 * b)) for i, (x, y, q) in enumerate(((120, 800, 250), (960, 760, 280), (330, 520, 190), (800, 470, 170)))]
        tumble18(c, t, -40, 1120, lerp(1170, 1580, b), 9, lerp(80, 170, b)); fell = ease(ramp(k, .46, .72)); sign18(c, 196, lerp(1290, 1400, b), 250, rot=-1.1 * fell)
        for i in range(12): v = (t * 2.4 + i / 12) % 1; puff(c, 540 + (i % 2 * 2 - 1) * (90 + 230 * v) + 20 * math.sin(i * 5), 1500 + 60 * v - 150 * v * (1 - v), 22 + 50 * v, rgb('F6E9FA'), .75 * (1 - v))
        bust(c, 540, 800 - hop + 40 * k, 172, t, hands=((-1.35, 1.7 + 1.0 * math.sin(w)), (1.35, 1.7 - 1.0 * math.sin(w))), bends=(1, -1), mood='shock', look=(.8 * math.sin(t * 5), -.2), tilt=.07 * math.sin(w), halo=False)
        if over > 0: R = random.Random(9); lobes18(c, [(lerp(-60, 1140, (i + .5) / 11), lerp(2350, 930, over) + R.uniform(-60, 90), R.uniform(170, 260), .8) for i in range(11)], 10, 'FFFFFF', '9AA6E4', 1, mix(rgb('7C8CD6'), INK, .6), 2200); lobes18(c, [(lerp(-60, 1140, (i + .5) / 9), lerp(-520, 520, over) + R.uniform(-60, 60), R.uniform(190, 280), 1) for i in range(9)], 10, 'FFFFFF', 'A6B2EC', 1, mix(rgb('7C8CD6'), INK, .6), -900)
    wash(c, (1, 1, 1), .95 * ease(ramp(k, .90, 1.0))); vignette(c, .26)
def s_missing(c, t, u, d):
    """Somebody should be standing here."""
    q = hook.at(9) - START['s_missing']; k = out_back(ramp(u, q - .30, q - .08), 1.8)
    with Cam(c, 1.0 + .07 * ease(u / d), 540, 820):
        mount18(c, 'night'); dark18(c, .46, [(86, 960, 300), (250, 960, 300), (826, 960, 300), (992, 960, 300)]); [small18(c, x, 1212 + dy, s, i, t, hands=((-.10, .16), (.20, .10)), face=1, lit=.95, look=(1 if x < 540 else -1, -.2), tool=('probe', 'shovel', 'probe', 'shovel')[i], lean=.03 * swing(t, 2, i)) for i, (x, dy, s) in enumerate(((86, 0, 392), (250, 12, 420), (826, 12, 420), (992, 0, 392)))]; glow(c, 540, 860, 380, rgb('9FB4FF'), .30 * k)
        outline18(c, 540, 850, 122, t, .35 + .65 * k, mark=False); (text(c, '?', 540, 850 + 122 * .42, 152 * max(.02, k), PAPER, stroke=12) if k > .05 else None); pile18(c, 1236, 'night', 2, 9)
    flakes18(c, t); vignette(c, .42)
def s_who(c, t, u, d):
    """He has a question. No, he does not."""
    x = hook.at(12) - START['s_who']; k = out_back(ramp(u, .02, .20), 1.8); q = u - x - .06; up = ease(ramp(u, 0, .18)) * (1 - .55 * ease(ramp(q, .05, .3)))
    with Cam(c, 1.0 + .08 * ease(u / d), 540, 860):
        mount18(c, 'night', dx=-60); him18(c, 500, 960, 208, t, hands=((-1.0, 3.2), (1.46, lerp(2.4, -.30, up))), bends=(1, -1), look=(.4, -.5) if q < 0 else (.1, .5), mood='calm' if q < 0 else 'shock', talk=.5 * abs(math.sin(t * 17)) * (q < 0), lit=1); bubble18(c, 566, 520, 520, 230, (560, 740), k); (text(c, 'WHO?', 566, 520 + 58, 170 * max(.02, k), INK) if k > .05 else None); cross_(c, 566, 520, 120, q)
    flakes18(c, t); vignette(c, .42)
def s_inside(c, t, u, d):
    """Like a washing machine."""
    a = u * 5.2 + .6; c.set_source_rgb(*rgb('8FA0E6')); c.paint(); soft(c, 540, 820, 900, 1000, (1, 1, 1), .75)
    for i in range(34): R = random.Random(i); r0 = 220 + 900 * R.random(); a0 = R.uniform(0, 6.28) + t * R.uniform(4.4, 6.4); c.new_path(); c.arc(540, 830, r0, a0, a0 + R.uniform(.25, .9)); c.set_source_rgba(*(rgb('FFFFFF') if i % 3 else rgb('6B7CCB')), .75 if i % 3 else .5); c.set_line_width(R.uniform(12, 40)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    [block18(c, 540 + math.cos(q) * r0, 830 + math.sin(q) * r0 * 1.15, sz, i, 'dusk', rot=t * 5 + i) for i in range(9) for q, r0, sz in [(i * .698 + t * 5.0, 380 + 60 * (i % 3), 70 + 26 * (i % 3))]]
    with Cam(c, 1.0 + .05 * math.sin(t * 9), 540, 830): c.save(); c.translate(540, 830); c.rotate(a); w = t * 15; hero(c, 0, 400, 850, feet=((-.20 + .05 * math.sin(w), -.05 - .04 * math.cos(w)), (.22 + .05 * math.cos(w), -.07)), hands=((-.24, -.06 + .06 * math.sin(w)), (.25, -.10 + .06 * math.cos(w))), mood='woozy'); c.restore()
    for i in range(4): soft(c, 540 + 520 * math.cos(t * 5 + i * 1.57), 830 + 640 * math.sin(t * 5 + i * 1.57), 330, 260, (1, 1, 1), .85)
    wash(c, (1, 1, 1), 1 - ease(ramp(u, 0, .14))); vignette(c, .30, (.10, .12, .35))
def s_swim(c, t, u, d):
    """Front crawl."""
    from assets_ice import prone
    a = u * 9.0; dy = 26 * math.sin(u * 7); arm = lambda q: (.75 - 2.25 * math.cos(q), .80 - 1.95 * math.sin(q)); x, y = lerp(560, 330, ease(u / d)), 812 + dy
    with Cam(c, 1.03, 540, 850, 6 * noise(t * 13), 6 * noise(t * 11, 2), -.035):
        mount18(c, 'dusk', dx=-210 + 120 * u, par=(.4, 1, 1)); R = random.Random(4); base = lambda X: 1010 + 40 * math.sin(X / 170 + t * 5) + 20 * math.sin(X / 70 - t * 6)
        lobes18(c, [(X, base(X) - 10, R.uniform(120, 190), .75) for i in range(12) for X in [((i * 130 - t * 900) % 1560) - 240]], 10, 'FFFFFF', '8E9BDE', 1, mix(rgb('7C8CD6'), INK, .6), 2000)
        for i in range(10): X = ((i * 211 - t * 1500) % 1500) - 200; line(c, [(X, 560 + 47 * i), (X + 190, 560 + 47 * i - 8)], 8, (1, 1, 1), .5)
        prone(c, x, y, 118, t, .06 * math.sin(u * 7) - .05, 1.2, (arm(a), arm(a + math.pi)), 0, True, (1, 1), mood='scared' if math.sin(a) > 0 else 'shock', look=(-.6, -.2)); lobes18(c, [(X, base(X) + 150, R.uniform(120, 200), .95) for i in range(13) for X in [((i * 118 - t * 1150) % 1534) - 230]], 10, 'FFFFFF', 'A3AEEA', 1, mix(rgb('7C8CD6'), INK, .6), 2000)
        [line(c, [(X, 1180 + 66 * i), (X + 240, 1172 + 66 * i)], 13, rgb('8E9BDE'), .40) for i in range(11) for X in [((i * 317 - t * (1500 + 60 * i)) % 1560) - 260]]; [block18(c, ((i * 263 - t * 1250) % 1500) - 200, 1010 - 90 * abs(math.sin(t * 5 + i)), 62 + 14 * (i % 3), i, 'dusk', rot=t * 6 + i) for i in range(5)]; [puff(c, x - 210 + 40 * math.sin(i * 3 + t * 20), y + 60 + 20 * i, 26 + 7 * i, (1, 1, 1), .8) for i in range(4)]
    vignette(c, .30)
def s_spat(c, t, u, d):
    """Ptoo."""
    p = t - SPAT; land = .54; gx, gy = 540, 1150; big = shake(t, SPAT + land, 24, 6, 40)
    with Cam(c, 1.04 + .05 * ease(u / d), 540, 900, 0, big):
        mount18(c, 'dusk')
        if p < 0:
            w = t * 15; [(line(c, [(gx + k * 46, gy + 30), (gx + k * (54 + 16 * math.sin(w + k)), gy - 120), (gx + k * 62 + 60 * math.sin(w + k * 1.4), gy - 236)], 74, INK), line(c, [(gx + k * 46, gy + 30), (gx + k * (54 + 16 * math.sin(w + k)), gy - 120), (gx + k * 62 + 60 * math.sin(w + k * 1.4), gy - 236)], 50, rgb('3A3F70')), rrect_(c, gx + k * 62 + 60 * math.sin(w + k * 1.4) - 62, gy - 300, 132, 72, 30, EMBER, 13)) for k in (-1, 1)]
        elif p < land:
            v = p / land; y = gy - 40 - 820 * 4 * v * (1 - v) * .82; c.save(); c.translate(gx, y - 150); c.rotate(-math.pi * 2 * (1 - v) ** 1.2 + 0); c.translate(0, 150); sit(c, 0, 0, 430, t, hug=0, mood='shock', look=(0, -1)); c.restore()
        else: q = p - land; sit(c, gx, gy + 6, 430 * (1 - .10 * math.exp(-q * 9) * math.cos(q * 30)), t, hug=.0, mood='woozy' if q < .55 else 'shock', look=(0, 0), tilt=.10 * math.exp(-q * 2) * math.sin(q * 16)); hy = gy + 6 - 430 + 430 * .27 * 1.34; [(oval(c, gx + sx, hy - 158 + sy, a, b), fill_stroke(c, rgb('F6F9FF'), 10)) for sx, sy, a, b in ((-46, 6, 60, 30), (44, 2, 52, 28), (0, -18, 48, 30))]
        pile18(c, 1172, 'dusk', 5, 7, (150, 250)); [block18(c, gx + math.cos(q) * 330 * p * 1.6, gy - 60 + math.sin(q) * 560 * p + 900 * p * p, 60 + 12 * (i % 4), i, 'dusk', rot=p * 9 * (1 if i % 2 else -1)) for i in range(11) for q in [-math.pi * (i + .5) / 11]] if 0 < p < 1.1 else None; snowpuff(c, gx, gy, p, 1.8, 3, 14); snowpuff(c, gx, gy + 10, p - land, 1.5, 5, 12)
    vignette(c, .32)

# ---------------- the party ----------------
def s_lights(c, t, u, d):
    """Lights come down the mountain, and then there are people under them."""
    q = party.at(4) - START['s_lights'] - .10; k = ease(ramp(u, 0, q)); p = ease(ramp(u, q, q + .32))
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 800):
        mount18(c, 'dusk', tod2='night', k=.55 + .45 * k); dark18(c, .34, [(190 + 120 * i, 800, 200) for i in range(7)])
        for i in range(9): v = (i + .5) / 9; X = lerp(360 + 440 * v, 60 + 960 * v, k); Y = lerp(620 + 34 * math.sin(i * 2.2), 985 + 40 * math.sin(i * 2.2), k) - 7 * abs(math.sin(t * 7 + i)); (beam18(c, X, Y, math.pi / 2 + .22 * math.sin(t * 2.4 + i * 2), lerp(170, 420, k), .20, .40 * (1 - p)), lamp18(c, X, Y, lerp(15, 30, k), 1 - p)) if p < .98 else None
        if p > .01:
            y = lerp(1500, 905, p); [resc18(c, 540 + X, y + dy, r, i, t, hands=((-1.0, 3.0), (1.0, 3.0)), look=(-X / 400, .3), lit=.96, hop=8 * abs(math.sin(t * 7 + i))) for i, (X, dy, r) in enumerate(((-420, -40, 112), (420, -40, 112), (-222, 10, 124), (222, 10, 124)))]; boss18(c, 540, y - 10, 138, t, look=(0, .4), hands=((-1.0, 3.2), (1.0, 3.2)))
    flakes18(c, t); vignette(c, .42)
def s_gear(c, t, u, d):
    """Now he looks like everybody else."""
    h, sv = party.at(11) - START['s_gear'], party.at(14) - START['s_gear']; k = ease(ramp(u, h - .62, h + .06)); g = ease(ramp(u, h + .22, h + .40)); v = out_back(ramp(u, h + .46, h + .66), 1.6); s_ = ramp(u, sv - .34, sv); got = s_ >= 1; b = 10 * math.exp(-max(0, u - h - .1) * 9) * math.cos((u - h) * 40) if u > h + .1 else 0
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 860):
        mount18(c, 'night'); [resc18(c, X, 830, 118, i, t, lit=.92, look=(1 if X < 540 else -1, .1)) for i, X in ((0, 96), (1, 984))]; x, y, r = 540, 900 + b, 176; hands = ((-1.0, 3.2), (1.42, 1.72) if got else (1.35, 1.9 - .6 * s_))
        him18(c, x, y, r, t, hands=hands, helm=max(.03, k), gog=None if k < .9 else g, vest=1 if v > .5 else 0, lamp=ramp(u, h + .3, h + .4), mood='shock' if u < h else 'calm', look=(0, -1) if u < h - .1 else (.8, .6) if u > sv - .3 else (0, 0), send=ramp(u, h + .7, h + .9))
        if u < h + .14: [sleeve(c, (x + k_ * 560, y - 60), (x + k_ * 190, y - r * (.98 + 2.6 * (1 - k))), 150, -k_, mt('C93A44', .95), rgb('2B2F5C')) for k_ in (-1, 1)]
        sx, sy = (x + 1.42 * r, y + 1.72 * r - 20) if got else (lerp(1240, x + 1.42 * r, s_), lerp(700, y + 1.72 * r - 20, s_) - 260 * math.sin(math.pi * s_)); shovel18(c, sx, sy, 560, .06 if got else 5 * (1 - s_) + .06, 1.0) if u > sv - .34 else None; sleeve(c, (x + r * .82, y + r * 1.75), (x + 1.42 * r, y + 1.72 * r), r, -1) if got else None
    flakes18(c, t); vignette(c, .42)
def s_dig(c, t, u, d):
    """No questions."""
    with Cam(c, 1.0 + .06 * ease(u / d), 620, 900):
        mount18(c, 'night'); dark18(c, .22, [(200 + 230 * i, 980, 260) for i in range(5)]); [digger18(c, x, 1190, s, t * 1.55 + ph, i, t, 1, .96) for i, (x, s, ph) in enumerate(((60, 360, 0), (268, 380, .02), (476, 400, .04)))]; digger18(c, 800, 1206, 510, t * 3.6, 0, t, 1, 1.0, him=True, look=(.6, .3)); pile18(c, 1236, 'night', 7, 9)
    flakes18(c, t); vignette(c, .42)
def s_title(c, t, u, d):
    """He, not you. That should make one think."""
    with Cam(c, 1.08 - .05 * ease(u / d), 540, 900):
        mount18(c, 'night'); dark18(c, .30, [(540, 1130, 420)]); [digger18(c, x, 1290, s, t * 1.5 + ph, i, t, f, .85) for i, (x, s, ph, f) in enumerate(((90, 300, 0, 1), (990, 300, .3, -1)))]; digger18(c, 500, 1330, 420, t * 3.4, 0, t, 1, 1.0, him=True, look=(.6, .3)); pile18(c, 1356, 'night', 3, 9)
    flakes18(c, t); title18(c, u, 668); vignette(c, .42)

# ---------------- what everybody knows about avalanches ----------------
def s_odds(c, t, u, d):
    """Flat for fifteen minutes, then a cliff."""
    q = fast.at(5) - START['s_odds']; e = fast.at(9) - START['s_odds']; v = lerp(.03, .43, clamp(u / q)) if u < q else .43 if u < e else lerp(.43, 1.0, ramp(u, e, e + .52) ** 1.6); z = 1.0 + .05 * ease(u / d)
    c.set_source_rgb(*rgb('1B2A6B')); c.paint(); vgrad(c, [(0, '0E1B4C'), (1, '3A56A8')], 0, 1100); [(c.new_path(), c.arc((i * 263) % 1080, 300 + (i * 97) % 240, 2 + i % 3, 0, 2 * math.pi), fillc(c, (1, 1, 1), .6)) for i in range(24)]
    with Cam(c, z, 540, 800, 0, shake(t, START['s_odds'] + e + .54, 20)):
        x, y, a, xc, yc = odds18(c, v, t, y0=720, y1=1180); k = out_back(ramp(u, fast.at(3) - START['s_odds'] - .08, fast.at(3) - START['s_odds'] + .14), 1.8); line(c, [(xc, yc - 6), (xc, yc - 330 * max(.02, k))], 24, INK); line(c, [(xc, yc - 6), (xc, yc - 330 * max(.02, k))], 11, rgb('C9D0EE'))
        if k > .05:
            with Cam(c, k, xc, yc - 345): rrect_(c, xc - 158, yc - 404, 316, 118, 24, SUN, 13); text(c, '15 MIN', xc, yc - 314, 88, INK)
        c.save(); c.translate(x, y - 8); c.rotate(a); fr = 1 if u > e else 0; [line(c, [(-96, -14), (86, -14), (112, -48)], w, col) for w, col in ((30, INK), (14, rgb('B9764A')))]; c.translate(-6, -20); hy = -8 * abs(math.sin(t * 16)) * fr; sit(c, 0, hy, 236, t, hug=0 if fr else 1, mood='shock' if u > q else 'calm', look=(1, .4)); c.restore()
        [line(c, [(x - 130 - 50 * i, y - 120 - 40 * i - 60 * fr), (x - 230 - 60 * i, y - 160 - 60 * i - 90 * fr)], 10, (1, 1, 1), .55 * fr) for i in range(3)]; text(c, 'HIS ODDS', 226, 1236, 74, rgb('E8F0FF')) if False else None
    vignette(c, .40)
def s_beac(c, t, u, d):
    """Somewhere under there it goes: beep."""
    p = ramp(u, 0, d)
    with Cam(c, 1.0 + .07 * ease(u / d), 540, 900):
        mount18(c, 'night', dy=-560, par=(.5, .5, 1)); c.rectangle(-100, 560, W + 200, 1800); lgrad(c, 0, 560, 0, 1500, ((0, 'DCE6FF', 1), (.25, 'A3B4EC', 1), (1, '4354A4', 1))); c.fill(); R = random.Random(2); [block18(c, R.uniform(0, 1080), 640 + R.uniform(0, 760), R.uniform(40, 110), i, 'night', 4) for i in range(26)]; line(c, [(X, 560 + 10 * math.sin(X / 90)) for X in range(-80, 1180, 20)], 24, rgb('FFFFFF')); small18(c, 210, 556, 250, 1, t, look=(1, .8), hands=((.10, .16), (.20, .16))); small18(c, 850, 556, 250, 3, t, face=1, look=(-1, .8), hands=((-.20, .16), (.02, .16)))
        for i in range(4): v = (t * .85 + i / 4) % 1; c.new_path(); c.arc(540, 1110, 60 + 520 * v, -math.pi * .86, -math.pi * .14); c.set_source_rgba(1, .45, .40, .85 * (1 - v)); c.set_line_width(15); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        outline18(c, 540, 860, 116, t, 1.0, mark=False); beacon18(c, 540, 1110, 216, -.06, 0.0, t=t)
    vignette(c, .42)
def s_switch(c, t, u, d):
    """Click. Click. Click."""
    f = rule.at(10) - START['s_switch']; z = 1.0 + .06 * ease(u / d); n = ('47', '31', '26')
    c.set_source_rgb(*rgb('1A2560')); c.paint(); soft(c, 540, 760, 800, 900, rgb('4A68C8'), .55); flakes18(c, t, .4)
    with Cam(c, z, 540, 780):
        for i, (x, y, r, a) in enumerate(((236, 860, 470, -.10), (540, 700, 520, 0), (846, 860, 470, .10))):
            m = ease(ramp(u, f - .10 + .16 * i, f - .02 + .16 * i)); j = 8 * math.exp(-max(0, u - f - .16 * i) * 14) * math.sin(u * 90) if u > f + .16 * i else 0; line(c, [(x + (x - 540) * .62, 2100), (x + 20 + (x - 540) * .10, y + r * .66)], 128, INK); line(c, [(x + (x - 540) * .62, 2100), (x + 20 + (x - 540) * .10, y + r * .66)], 88, rgb('C93A44')); None and sleeve(c, (x + (x - 540) * .5, y + 900), (x + 20, y + r * .60), 210, 1 if x < 540 else -1, rgb('C93A44'), rgb('2B2F5C')); beacon18(c, x, y + j, r, a, m, n[i], arrow=.5 * math.sin(t * 5 + i), t=t); c.save(); c.translate(x - math.sin(a) * -r * .4 + r * .02, y + r * .48); c.rotate(a); rr(c, -r * .26, -r * .10, r * .60, r * .24, r * .11); fill_stroke(c, rgb('2B2F5C'), 14); c.restore()
    vignette(c, .42)
def s_notme(c, t, u, d):
    """Of course. Everybody."""
    k = ease(ramp(u, .25, .62)); th = out_back(ramp(u, .02, .22), 1.6)
    with Cam(c, 1.0 + .10 * ease(u / d), 470, 900):
        mount18(c, 'night', dx=-120); [resc18(c, X, 880, 108, i, t, lit=.9, look=(.2, .4), hands=((-.4, 2.3), (.4, 2.3)), front=(True, True)) for i, X in ((2, 130), (4, 962))]; x, y, r = 540, 860, 196; him18(c, x, y, r, t, hands=((-1.0, 3.2), (1.5, lerp(2.6, 1.05, th))), mood='happy' if (t * .9) % 1 < .8 else 'calm', look=(.1, .1), send=1.0); thumb18(c, x + 1.5 * r, y + lerp(2.6, 1.05, th) * r - 8, 92, .08)
        lx, ly = x - r * .52, y + r * 2.12
        if k > .02: R_ = 172 * k; px, py = 262, 1040; line(c, [(lx, ly), (px, py)], 8, rgb('FF7A6A'), .8 * k); c.new_path(); c.arc(px, py, R_ + 9, 0, 2 * math.pi); fillc(c, INK); c.save(); c.new_path(); c.arc(px, py, R_, 0, 2 * math.pi); c.clip(); c.set_source_rgb(*rgb('14307A')); c.paint(); beacon18(c, px, py + 118 * k, 420 * k, -.04, 0.0, t=t); c.restore(); c.new_path(); c.arc(px, py, R_, 0, 2 * math.pi); c.set_source_rgb(*rgb('FF7A6A')); c.set_line_width(10); c.stroke()
    flakes18(c, t); vignette(c, .40)

# ---------------- zero feet ----------------
def s_zerof(c, t, u, d):
    """The arrow knows."""
    q = zero.at(2) - START['s_zerof']; n = '0' if u > q - .05 else str(int(lerp(26, 1, clamp(u / max(.05, q - .05))))); a = 1.4 * math.exp(-u * 6) * math.sin(u * 22)
    with Cam(c, 1.0 + .10 * ease(u / d), 540, 700):
        mount18(c, 'night'); him18(c, 540, 560, 118, t, hands=((-1.9, .1 + .3 * math.sin(t * 12)), (1.0, 3.2)), bends=(1, -1), mood='happy', send=1.0, look=(0, .2)); pile18(c, 880, 'night', 4, 8, (110, 190)); beacon18(c, 540, 1030, 520, .02 * math.sin(t * 3), 1.0, n, arrow=a, t=t); [(c.save(), c.translate(540 + k * 176, 1130), c.rotate(k * -.12), rr(c, -70, -84, 140, 230, 64), fill_stroke(c, rgb('2B2F5C'), 16), c.restore()) for k in (-1, 1)]
    flakes18(c, t); vignette(c, .42)
def s_hole(c, t, u, d):
    """Right here, then."""
    n = zero.at(6) - START['s_hole']; go = u < n - .10; b = 14 * abs(math.sin(t * 16)) * go
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 880):
        mount18(c, 'night'); [resc18(c, X, 760, 96, i, t, lit=.88, look=(1 if X < 540 else -1, .7), hands=((-.45, 2.2), (.45, 2.2))) for i, X in ((1, 118), (3, 966))]; pile18(c, 1010, 'night', 9, 9, (120, 210)); oval(c, 540, 1090, 330, 86); fill_stroke(c, mix(rgb('2C3C80'), INK, .5), 14, mix(rgb('5668B4'), INK, .6)); c.save(); c.rectangle(-100, -100, W + 200, 1090 + 100 + 40); c.clip(); him18(c, 540, 830 + b, 150, t, hands=((-1.35, 1.9 + .7 * math.sin(t * 16)), (1.35, 1.9 - .7 * math.sin(t * 16))) if go else ((-1.75, 1.1), (1.75, 1.1)), bends=(1, -1) if go else (-1, 1), mood='calm' if go else 'sad', look=(0, .9) if u < n + .28 else (0, -.1), send=1.0); c.restore(); pile18(c, 1150, 'night', 11, 8, (90, 160))
        if go: R = random.Random(int(t * 9)); [block18(c, 540 + (1 if i % 2 else -1) * (90 + 420 * v), 960 - 460 * v + 520 * v * v, 40 + 40 * R.random(), i, 'night', 4, rot=t * 9 + i) for i in range(12) for v in [((t * 2.1 + i / 12) % 1)]]
    flakes18(c, t); vignette(c, .42)
def s_over(c, t, u, d):
    """Wherever he goes."""
    m = ease(ramp(u, zero.at(7) - START['s_over'], zero.at(9) - START['s_over'] + .10)); z0 = zero.at(10) - START['s_over']; hx, hy = lerp(330, 660, m), lerp(1010, 722, m); hs = 236
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 800):
        above18(c, 'night'); hole18(c, 330, 1010, 118, 'night', 1); hole18(c, 190, 640, 100, 'night', 3)
        for i in range(8): a = i * .785 + .25; tx, ty = lerp(330, 660, ease(ramp(m, .12 + .05 * (i % 3), 1))), lerp(1010, 722, ease(ramp(m, .12 + .05 * (i % 3), 1))); X, Y = tx + math.cos(a) * 318, ty + math.sin(a) * 318; restop18(c, X, Y, 176, math.atan2(hy - Y, hx - X), i, t, beam=1.0)
        himtop18(c, hx, hy, hs, math.atan2(-290, 330) + .3 * math.sin(t * 3), t, dig=1.0); v = (t * 1.6) % 1; glow(c, hx, hy, 210, rgb('FF6A5A'), .30 * (1 - v)); c.new_path(); c.arc(hx, hy, 60 + 170 * v, 0, 2 * math.pi); c.set_source_rgba(1, .45, .40, .8 * (1 - v)); c.set_line_width(10); c.stroke(); k = out_back(ramp(u, z0 - .06, z0 + .16), 1.9)
        if k > .04:
            with Cam(c, k, 540, 1140): rrect_(c, 312, 1066, 456, 150, 40, rgb('0E1A2E'), 14); text(c, '0 FEET', 540, 1178, 122, rgb('9CF7B4'))
    vignette(c, .40)

# ---------------- hello ----------------
def s_yell(c, t, u, d):
    k = ease(ramp(u, .05, .30))
    with Cam(c, 1.0 + .10 * ease(u / d), 540, 860): mount18(c, 'night', dx=-300); him18(c, 540, 880, 190, t, hands=((-.80, lerp(3.0, .70, k)), (.80, lerp(3.0, .70, k))), bends=(-1, 1), mood='calm', look=(0, -.5), talk=.2 + .3 * k, tilt=-.05 * k, send=1.0)
    flakes18(c, t); vignette(c, .42)
def s_myth(c, t, u, d):
    """The mountain does not care."""
    q = t - yell.at(12) + .02; n = u * 1.0
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 760, 0, shake(t, yell.at(12), 16)):
        mount18(c, 'night'); x, y = 210, 1130; [(c.new_path(), c.arc(x + 90, y - 150, 90 + 760 * v, -1.15, -.18), c.set_source_rgba(1, .90, .55, .9 * (1 - v)), c.set_line_width(17), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for i in range(5) for v in [((t * 1.1 + i / 5) % 1)]]
        small18(c, x - 30, y + 20, 430, 0, t, him=True, hands=((.12, -.02), (.20, .02)), look=(1, -.6)); path(c, ('M', x + 52, y - 178), ('L', x + 190, y - 270), ('L', x + 214, y - 96), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, SUN, 14); oval(c, x + 202, y - 183, 24, 88, .13); fill_stroke(c, mix(SUN, INK, .25), 12); pile18(c, 1168, 'night', 6, 9)
        if u < d: z = clamp(u * 1.4); [text(c, 'Z', 640 + 44 * i, 470 - 58 * i - 14 * math.sin(t * 2 + i), 60 + 16 * i, rgb('DDE8FF')) for i in range(3) if z > .3 * i]
        if q > 0: k = out_back(q / .16, 1.3); c.save(); c.translate(600, 760); c.rotate(-.14); z = lerp(2.4, 1.0, clamp(q / .09)); c.scale(z, z); a = clamp(q / .06); c.push_group(); rrect_(c, -290, -130, 580, 236, 34, rgb('E8384F'), 0); rr(c, -262, -104, 524, 184, 22); c.set_source_rgb(*PAPER); c.set_line_width(12); c.stroke(); text(c, 'MYTH', 0, 58, 200, PAPER, track=6); c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    flakes18(c, t); vignette(c, .42)
def s_hello(c, t, u, d):
    k = ease(ramp(u, 0, .10))
    with Cam(c, 1.04 - .04 * ease(u / d), 540, 860): mount18(c, 'night', dx=-300); him18(c, 540, 1010, 150, t, hands=((-.92, .66), (.92, .66)), bends=(-1, 1), mood='laugh', talk=1.0 - .5 * ramp(u, .4, .7), look=(0, -.6), tilt=-.06, send=1.0)
    soundword(c, 'HELLO!', 540, 580, 268, SUN_L, u + .06, 1.6, 0, -60, -.05, .30, step_=.028); flakes18(c, t); vignette(c, .40)
def s_alive(c, t, u, d):
    """Everybody freezes. Then everybody digs."""
    q = alive.at(1) - START['s_alive']; tk = talk_amt(alive, t); still = u < q; f = ease(ramp(u, 0, .12)); j = 0 if still else 20 * abs(math.sin(t * 13))
    with Cam(c, 1.0 + .10 * ease(u / d), 540, 800, 0, 0):
        mount18(c, 'night', dx=-120); [resc18(c, X, 860, 104, i, t, lit=.92, look=(1 if X < 540 else -1, 0) if still else (0, -.4), hop=0 if still else 26 * abs(math.sin(t * 12 + i)), hands=((-.45, 2.2), (.45, 2.2)) if still else ((-1.5, -.7), (1.5, -.7)), bends=(1, -1), cheer=0 if still else 1, talk=.8) for i, X in ((0, 112), (1, 972))]
        boss18(c, 540, 800 - j, 186, t, hands=((-1.0, 3.2), (1.42, lerp(1.8, -1.12, f))) if still else ((-1.7, -.9), (1.7, -.9)), bends=(1, -1), talk=tk, wide=1.0, look=(-.5 * still, 0))
    flakes18(c, t if not still else START['s_alive']); vignette(c, .42)

# ---------------- midnight ----------------
def s_dogin(c, t, u, d):
    """Finally, a professional."""
    k = ease(ramp(u, .15, .9)); p = dog.at(5) - START['s_dogin']
    with Cam(c, lerp(1.0, 1.16, k), 540, 760):
        mount18(c, 'night', dy=-60); dark18(c, .52, [(540, 700, 560)]); [beam18(c, bx, 1500, -math.pi / 2 + a, 1500, .10, .42) for bx, a in ((-60, .42), (1140, -.42))]; glow(c, 540, 700, 420, rgb('FFF1C0'), .45); [block18(c, 540 + dx, 1070 + dy, s, i, 'night') for i, (dx, dy, s) in enumerate(((-190, 60, 330), (200, 70, 340), (0, 110, 520)))]; dogsit18(c, 540, 940, 560, t, wag=0, look=(.8, -.3), lids=.30, lit=1.0, ears=.10 + .06 * math.sin(t * 3)); pile18(c, 1190, 'night', 8, 9)
        if u > p: v = ramp(u, p, p + .5); [line(c, [(540 + math.cos(a) * (330 + 90 * v), 640 + math.sin(a) * (330 + 90 * v)), (540 + math.cos(a) * (400 + 120 * v), 640 + math.sin(a) * (400 + 120 * v))], 12, SUN_L, 1 - v) for a in [i * .524 for i in range(12)]]
    flakes18(c, t, .9, .8, True); vignette(c, .50)
def s_dogrun(c, t, u, d):
    """No hesitation at all."""
    k = clamp(u / (d - .05)); q = k ** 1.7
    with Cam(c, 1.0, 540, 800, 5 * noise(t * 12), 5 * noise(t * 10, 1)):
        mount18(c, 'night'); [resc18(c, X, lerp(860, 940, k), lerp(70, 104, k), i, t, lit=.92, look=((540 - X) / 300, .5)) for i, X in ((0, 90), (2, 250), (5, 850), (1, 1000))]; dogrun18(c, 540 + 60 * math.sin(u * 5) * (1 - k), lerp(1000, 1270, q), lerp(170, 860, q), t, tongue=.8, lids=.06, look=(0, .1)); R = random.Random(int(t * 12)); [puff(c, 540 + R.uniform(-1, 1) * lerp(80, 420, q), lerp(1005, 1290, q) + R.uniform(-20, 20), R.uniform(10, 26) * (1 + 3 * q), (.93, .96, 1), .7) for _ in range(12)]; pile18(c, 1360, 'night', 4, 8)
    flakes18(c, t); vignette(c, .44)
def dogs_two(c, t, u, d, him=None, dg=None, tod='night', dx=-210, back=True):
    """He on the left, Doug on the right."""
    mount18(c, tod, dx=dx); [resc18(c, X, 760, 84, i, t, lit=.88, look=(-.3, .5), hands=((-.45, 2.2), (.45, 2.2))) for i, X in ((1, 560), (3, 1010))] if back else None; dogsit18(c, 772, 1190, 640, t, **(dg or {})); him18(c, 290, 760, 150, t, **(him or {}))
def s_dogsit(c, t, u, d):
    """He has found him."""
    s_ = dog.at(11) - START['s_dogsit']; land = ease(ramp(u, 0, .18)); b = max(0, math.sin(math.pi * clamp((t - BARK) / .20))) + max(0, math.sin(math.pi * clamp((t - BARK - .32) / .20))); z = 1.0 + .05 * ease(u / d)
    with Cam(c, z, 540, 800, 0, 9 * b): dogs_two(c, t, u, d, dict(hands=((-1.0, 3.2), (1.0, 3.2)), look=(1, .3), mood='calm', send=1.0, blink=1 if .3 < u < .4 else 0), dict(look=(-1, -.1), lids=.12, bark=b, point=0, wag=1.0, tilt=-.10 * b, lean=.05 * (1 - land), ears=.25 * b)); pile18(c, 1240, 'night', 10, 9)
    [soundword(c, 'WOOF!', 700, 560 - 70 * i, 170 + 20 * i, SUN_L, t - BARK - .32 * i, .62, 40, -40, .06 - .14 * i, .2, step_=.012) for i in (0, 1)]; flakes18(c, t); vignette(c, .42)
def s_good(c, t, u, d):
    """Such a clever dog. Now off he goes."""
    p = dog.at(17) - START['s_good']; pat = math.sin(t * 11) * (u < p); pt = ease(ramp(u, p - .02, p + .24)); lk = ease(ramp(u, p + .55, p + .72))
    with Cam(c, 1.0 + .10 * ease(u / d) + .10 * lk, lerp(540, 700, lk), 800):
        dogs_two(c, t, u, d, dict(hands=((-1.0, 3.2), (lerp(2.42, 1.75, pt), lerp(-.62 + .16 * pat, .30, pt))), bends=(1, -1), look=(1, .2), mood='happy' if u < p else 'calm', talk=0, send=1.0), dict(look=(lerp(-1, 0, lk), 0), lids=lerp(.30, .56, ramp(u, p, p + .3)), brow=1.0 * ease(ramp(u, p + .10, p + .3)), wag=0 if u > p else .4, point=0, blink=1 if p + 1.0 < u < p + 1.1 else 0)); pile18(c, 1240, 'night', 10, 9)
        if pt > .05: x, y = 290 + 1.75 * 150, 760 + .35 * 150; [line(c, [(x + 40 + 46 * i, y - 150), (x + 76 + 46 * i, y - 150)], 14, PAPER, .0) for i in range(3)]
    flakes18(c, t); vignette(c, .42)

# ---------------- 3 AM ----------------
def s_pic(c, t, u, d):
    """He was gold that day."""
    q1, q2 = photo.at(6) - START['s_pic'], photo.at(8) - START['s_pic']; k = ease(ramp(u, 0, .22)); r1, r2 = ease(ramp(u, q1 - .04, q1 + .20)), ease(ramp(u, q2 - .04, q2 + .24)); x, y, w = 540, lerp(1500, 760, k), 640
    with Cam(c, 1.0 + .10 * ease(u / d), 540, 660):
        mount18(c, 'late', dx=-150); dark18(c, .45, [(540, 760, 640)]); flyer18(c, x, y, w, -.02 + .012 * math.sin(t * 2), t, 1.0); [(c.save(), c.translate(x + s_ * w * .53, y + w * .56), c.rotate(s_ * -.10), rr(c, -70, -120, 140, 250, 66), fill_stroke(c, EMBER, 18), rr(c, -92, 100, 184, 1100, 40), fill_stroke(c, TEAL, 18), c.restore()) for s_ in (-1, 1)]
        for r_, cx, cy, a, b in ((r1, x - 10, y - 118, 186, 92), (r2, x - 34, y - 14, 160, 172)):
            if r_ > .02: c.save(); c.translate(cx, cy); c.rotate(-.12); c.scale(a, b); c.new_path(); c.arc(0, 0, 1, -1.2, -1.2 + 2 * math.pi * r_ * 1.04); c.restore(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*rgb('E8384F')); c.set_line_width(17); c.stroke()
    flakes18(c, t); vignette(c, .44)
def s_easy(c, t, u, d):
    """Look. Look at it. LOOK."""
    k = out_back(ramp(u, .10, .36), 1.3); f = 300 * math.sin(t * 0); sway = .8 * math.sin(u * 2.6); tap = .03 * math.sin(t * 17) * (u > .9)
    with Cam(c, 1.0 + .07 * ease(u / d), 560, 800):
        mount18(c, 'late', dx=-260); x, y, r = 262, 790, 160; him18(c, x, y, r, t, hands=((-.72 + .05 * sway, -.42), (1.0, 3.2)), bends=(-1, -1), look=(-1.1, -.2 + .3 * sway), mood='calm', send=1.0, tilt=-.04); hx, hy = lerp(860, 606, k), lerp(1250, 720, k); dogsit18(c, 870, 1200, 640, t, side=-1, hold=((hx + 40 - 870) / 640, (hy + 186 - 1200) / 640), look=(-1 if u < .9 else 0, -.1 if u < .9 else .1), lids=.20 if u < .9 else .50, brow=ease(ramp(u, .9, 1.1)), wag=0); flyer18(c, hx, hy, 276, -.05 + tap, t); leg18(c, (hx + 92, hy + 290), (hx + 48, hy + 178), 60, 1.0); pile18(c, 1240, 'late', 12, 9)
    flakes18(c, t); vignette(c, .42)
def s_twenty(c, t, u, d):
    """Twenty people. For one guy."""
    pan = lerp(-60, 60, ease(u / d)); q = love.at(4) - START['s_twenty']
    with Cam(c, lerp(1.22, 1.0, ease(ramp(u, 0, d * .8))), 540, 1000):
        mount18(c, 'late', dx=-210 - pan * .3); dark18(c, .30, [(60 + 160 * i, 1000 + 40 * (i % 2), 230) for i in range(8)]); P = [(X0 + (1080 / n) * (i + .5) * 1.04 - 20 + 14 * math.sin(i * 2.7 + r_), Y + 9 * math.sin(i * 1.9 + r_), S, r_ * 7 + i, i) for r_, (n, Y, S, X0) in enumerate(((7, 930, 118, -8), (7, 1022, 170, 24), (6, 1150, 244, -10))) for i in range(n)]
        for x, y, s, j, i in P: X = x - pan * (s / 170); f = 1 if j % 2 else -1; me = j == 17; digger18(c, X, y, s, t * (1.0 + .1 * (j % 4)) * (1.8 if me else 1) + j * .37, j, t, f, .92, tod='late', him=me) if j % 3 != 1 or me else small18(c, X, y, s, j, t, tool='probe', hands=((.05, .05 + .03 * math.sin(t * 4 + j)), (.13, .10 + .03 * math.sin(t * 4 + j))), look=(.3, .8), lit=.92)
        pile18(c, 1262, 'late', 14, 9)
        f_ = love.at(11) - START['s_twenty']; go = ease(ramp(u, f_ - .10, f_ + .12)); k = out_back(ramp(u, q - .05, q + .13), 1.8); x20 = lerp(540, 372, go)
        if k > .04:
            with Cam(c, k, x20, 560): text(c, '20', x20, 640, 260, SUN_L, stroke=20)
        if go > .05: text(c, 'FOR', 602, 610, 96 * go, PAPER, stroke=13)
        kk = out_back(ramp(t, love.at(13) - .06, love.at(13) + .14), 1.9); text(c, '1', 760, 650, 280 * max(.02, kk), EMBER, stroke=21) if kk > .04 else None
    flakes18(c, t, .95, .9, True); vignette(c, .46)
def cup18(c, x, y, s, t):
    """Hot chocolate."""
    rrect_(c, x - s * .42, y - s * .5, s * .84, s, s * .16, rgb('5CC8E8'), s * .13); [(c.new_path(), c.move_to(x + dx * s, y - s * .65), c.curve_to(x + (dx + .2) * s, y - s * .95, x + (dx - .2) * s, y - s * 1.2, x + dx * s + 5 * math.sin(t * 3), y - s * 1.6), c.set_source_rgba(1, 1, 1, .6), c.set_line_width(s * .10), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for dx in (-.16, .16)]
def s_lucky(c, t, u, d):
    """Whoever he is."""
    q = love.at(19) - START['s_lucky']; ln = ease(ramp(u, .15, .75)); sg = .5 - .5 * math.cos(u * 2.4)
    with Cam(c, 1.0 + .08 * ease(u / d), 540, 860):
        mount18(c, 'late', dx=-40); [lamp18(c, x, y - 4 * abs(math.sin(t * 5 + x)), r) for x, y, r in ((90, 900, 10), (210, 930, 12), (840, 905, 10), (960, 935, 13), (640, 880, 8), (420, 890, 8))]; him18(c, 372, 800, 168, t, hands=((.10, 1.46), (.62, 1.50)), bends=(1, -1), look=(.2, -.9 + .2 * sg), mood='calm', blink=1 if q + .2 < u < q + .32 else 0, send=1.0, snow_=.8); cup18(c, 372 + .36 * 168, 800 + 1.32 * 168, 96, t); c.save(); c.translate(800, 1200); c.rotate(-.16 * ln); dogsit18(c, 0, 0, 610, t, side=1, look=(-1, -.3), lids=.52, brow=0, sad=.6, wag=.15); c.restore(); pile18(c, 1236, 'late', 16, 8)
    flakes18(c, t, .8, .3); vignette(c, .46)

# ---------------- 7:50 AM ----------------
def s_sun(c, t, u, d):
    k = ease(ramp(u, .05, d)); SUNNY[0] = 0
    with Cam(c, 1.08 - .06 * ease(u / d), 540, 700): mount18(c, 'late', t, sun=(205, lerp(560, 352, k), 66, clamp(k * 1.5)), tod2='dawn', k=ease(ramp(u, 0, d * .85))); [small18(c, x, 1236, 300 + 14 * (i % 2), i, t, lit=.96, look=(.3, -1), hands=((-.10, .20), (.14, .16)), face=1) for i, x in enumerate((90, 250, 810, 980))]; small18(c, 520, 1246, 370, 0, t, him=True, look=(.4, -1), hands=((-.14, .20), (.14, .20))); pile18(c, 1262, 'late', 5, 9); c.push_group(); pile18(c, 1262, 'dawn', 5, 9); c.pop_group_to_source(); c.paint_with_alpha(ease(ramp(u, 0, d * .85)))
    vignette(c, .28)
def s_face(c, t, u, d):
    """The light comes down his forehead, and he looks like his picture again."""
    off = ease(ramp(u, .02, .30)); g = ramp(t, GOLD - .05, GOLD + .50); m = t - MATCH; fl = out_back(ramp(t, MATCH - .22, MATCH), 1.3); x, y, r = 500, 800, 190; lk = (0, -.5) if m < -.05 else (1.0, 0) if m < .30 else (-1.0, .1)
    with Cam(c, 1.0 + .12 * ease(u / d), 540, 760):
        mount18(c, 'dawn', t, sun=(780, 270, 78, 1)); q = lambda i: 1 if m > .10 + .12 * i else 0; [resc18(c, X, 830, 92, i, t, look=((x - X) / 300, 0) if q(i) else (-(x - X) / 400, .3), up=q(i), lamp=0, hands=((-.45, 2.2), (.45, 2.2)), tilt=.06 * (1 if X < 540 else -1) * q(i)) for i, X in ((0, 70), (1, 240), (2, 840), (3, 1000))]
        F = dict(mood='happy' if m < .28 else 'calm', look=lk, halo=False); him18(c, x, y, r, t, hands=((-1.0, 3.2), (1.30, 2.0)), helm=0, gog=None, sun=0.0, send=1.0, **F)
        if g > 0:      # gold from the top down
            c.save(); c.rectangle(x - 420, y - 420, 840, 420 - r * 1.5 + 420 * 0 + r * 2.7 * ease(g) + 0); c.clip(); head(c, x, y, r, sun=1.0, **F); c.restore(); yl = y - r * 1.5 + r * 2.7 * ease(g); (glow(c, x, yl, 300, rgb('FFE9A8'), .8 * math.sin(math.pi * g)) if g < 1 else None)
        c.save(); c.translate(x + 1.30 * r, y + 2.0 * r + 30); c.rotate(.5); c.translate(0, 60); helm18(c, 120, 14, lamp=0); c.restore(); sleeve(c, (x + r * .82, y + r * 1.75), (x + 1.30 * r, y + 2.0 * r), r, -1)
        if fl > .02: fx = lerp(1300, 842, fl); flyer18(c, fx, 640, 330, .04, t); leg18(c, (fx + 120, 1300), (fx + 70, 850), 62, 1.0)
        if m > .02: v = clamp(m / .5); [line(c, [(x + math.cos(a) * (250 + 60 * v), y - 40 + math.sin(a) * (250 + 60 * v)), (x + math.cos(a) * (330 + 100 * v), y - 40 + math.sin(a) * (330 + 100 * v))], 13, SUN, 1 - v) for a in [i * .449 + .2 for i in range(14)]]
        pile18(c, 1240, 'dawn', 9, 9)
    vignette(c, .26)
def s_found(c, t, u, d):
    tk = talk_amt(found, t); j = 18 * abs(math.sin(t * 11))
    with Cam(c, 1.0 + .12 * ease(u / d), 540, 800): mount18(c, 'dawn', t, dx=-60, sun=(250, 300, 78, 1)); boss18(c, 540, 800 - j, 212, t, hands=((-1.62, -.62), (1.62, -.62)), bends=(1, -1), talk=tk, wide=1.0, sun=1.0, lamp=0)
    vignette(c, .28)
def crowd18(c, t, base=900, jump=1.0, arms=True, lamp=0):
    for i, (X, dy, r) in enumerate(((-6, -70, 86), (190, -84, 86), (880, -84, 86), (1080, -70, 86), (96, 20, 104), (984, 20, 104))): resc18(c, X, base + dy, r, i, t, hands=((-1.5, -.75), (1.5, -.75)) if arms else None, bends=(1, -1), cheer=1, up=1, talk=.6 + .4 * math.sin(t * 9 + i), lamp=lamp, hop=jump * 34 * abs(math.sin(t * 10 + i * 1.3)), look=(0, -.2), cry=.6 if i % 2 else 0)
def s_cheer(c, t, u, d):
    """Good for him!"""
    j = 40 * abs(math.sin(t * 10.5))
    with Cam(c, 1.0 + .07 * ease(u / d), 540, 820):
        mount18(c, 'dawn', t, sun=(700, 280, 78, 1)); [(c.save(), c.translate(X, 640 - 460 * v * (1 - v) * 4 * h + 560 * v * 0), c.rotate(u * w), helm18(c, 62, 9, ('E8413F', 'F2A93B')[i % 2], lamp=0), c.restore()) for i, (X, h, w, p) in enumerate(((150, .75, 7, 0), (400, .95, -6, .1), (690, .85, 8, .05), (930, .7, -7, .15))) for v in [clamp((u + p) / 1.5)]]; crowd18(c, t); him18(c, 540, 850 - j, 168, t, hands=((-1.6, -.62), (1.6, -.62)), bends=(1, -1), helm=0, gog=None, mood='laugh', talk=.8, sun=1.0, send=.8); pile18(c, 1250, 'dawn', 3, 9)
        for i in range(26): R = random.Random(i); X = R.uniform(0, W); Y = (R.uniform(-400, 1100) + 420 * u * R.uniform(.7, 1.2)) % 1250; c.save(); c.translate(X + 20 * math.sin(t * 4 + i), Y); c.rotate(t * 4 + i); c.rectangle(-9, -14, 18, 28); fillc(c, (SUN, rgb('E8475F'), TEAL, PAPER)[i % 4]); c.restore()
    vignette(c, .26)
def s_hug(c, t, u, d):
    """Very friendly people."""
    k = ease(ramp(u, .02, .28)); sq = .03 * math.sin(t * 13)
    with Cam(c, 1.0 + .08 * ease(u / d), 540, 820):
        mount18(c, 'dawn', t, sun=(700, 280, 78, 1)); [resc18(c, lerp(X0, X, k), 720 + dy, 100, i, t, cheer=1, up=1, lamp=0, talk=.3, tilt=tl, look=((540 - X) / 260, .3), cry=1) for i, (X0, X, dy, tl) in enumerate(((-200, 236, 0, .16), (1280, 850, 0, -.16)))]; him18(c, 540, 830, 172, t, helm=0, gog=None, mood='happy' if (u * 1.3) % 1 < .75 else 'calm', look=(0, .1), sun=1.0, send=.8, tilt=sq); [resc18(c, lerp(X0, X, k), 960 + dy, 112, i + 2, t, cheer=1, up=1, lamp=0, talk=.3, tilt=tl, look=((540 - X) / 260, -.3), cry=1) for i, (X0, X, dy, tl) in enumerate(((-260, 236, 0, .22), (1340, 846, 0, -.22)))]
        for x0, y0, x1, y1, col in ((120, 1190, 690, 1090, 'C93A44'), (962, 1190, 400, 1140, 'C93A44'), (150, 960, 640, 1016, 'C93A44')): line(c, [(lerp(x0 - 300 * (x0 < 540) + 300 * (x0 > 540), x0, k), y0), (lerp(x0, x1, k), y1)], 78, INK); line(c, [(lerp(x0 - 300 * (x0 < 540) + 300 * (x0 > 540), x0, k), y0), (lerp(x0, x1, k), y1)], 52, rgb(col)); c.new_path(); c.arc(lerp(x0, x1, k), y1, 40, 0, 2 * math.pi); fill_stroke(c, rgb('2B2F5C'), 13)
        b = ease(ramp(u, .55, .8)); dogface18(c, 806, lerp(1500, 1112, b), 112, look=(-1, -.8), lids=.05, tongue=1.0 * b, glad=1, ears=.3 * abs(math.sin(t * 8)), tilt=-.12)
    vignette(c, .26)
def s_end(c, t, u, d):
    """Everybody, look at the camera. Everybody points. He would love to meet him."""
    q = end.at(5) - START['s_end']; lk = math.sin(u * 3.0); pt = ease(ramp(u, .10, .36)); fl = ramp(t, FLASH - .10, FLASH); pal = ease(ramp(t, end.t1 + .05, end.t1 + .32)); who = u > q
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 800):
        mount18(c, 'dawn', t, sun=(700, 280, 78, 1)); boss18(c, 540, 548, 106, t, look=(0, .8), happy=1, sun=1, lamp=0)
        for i, (X, Y, r) in enumerate(((196, 620, 92), (884, 620, 92), (366, 590, 86), (716, 590, 86), (86, 800, 100), (994, 800, 100))): s_ = 1 if X < 540 else -1; resc18(c, X, Y, r, i, t, cheer=1, up=1, lamp=0, talk=.2, look=(s_, .2), tilt=.05 * s_)
        jab = lambda i: 16 * math.sin(t * 9 + i * 1.7) * pt; him18(c, 540, 850, 176, t, hands=((-1.0, 3.2), (1.0, 3.2)), helm=0, gog=None, mood='calm' if who else 'happy', look=(1.1 * lk, -.1) if who else (0, 0), sun=1.0, send=.8, tilt=.05 * lk * who); dogsit18(c, 846, 1236, 420, t, side=-1, palm=pal, look=(-.8, -.6) if pal < .3 else (0, 0), lids=.56, brow=0, wag=.2)
        for i, (ax, ay, hx, hy) in enumerate(((-60, 900, 262, 806), (-60, 1160, 286, 990), (1140, 640, 806, 720), (395, 470, 418, 575), (685, 470, 662, 575))): dx, dy = 540 - hx, 850 - hy; m = math.hypot(dx, dy); hx, hy = hx + dx / m * jab(i), hy + dy / m * jab(i); point18(c, (ax, ay), (lerp(ax, hx, pt), lerp(ay, hy, pt)), 104 if i > 2 else 122)
        pile18(c, 1262, 'dawn', 2, 9)
    vignette(c, .26)
    if t > end.t1 + .30:      # the frame of a camera
        a = ramp(t, end.t1 + .30, end.t1 + .45); [line(c, [(X, Y + sy * 150), (X, Y), (X + sx * 150, Y)], 16, PAPER, a) for X, Y, sx, sy in ((90, 330, 1, 1), (990, 330, -1, 1), (90, 1180, 1, -1), (990, 1180, -1, -1))]
    wash(c, (1, 1, 1), fl ** 1.5)

SHOTS = [(0, s_wave), (hook.at(5) - .06, s_missing), (hook.at(10) - .08, s_who), (call.t0 - .05, s_inside), (call.at(5) - .06, s_swim), (call.at(9) - .05, s_spat), (party.t0 - .05, s_lights), (party.at(7) - .06, s_gear), (party.at(15) - .06, s_dig), (title.t0 - .06, s_title),
         (fast.t0 - .05, s_odds), (rule.t0 - .05, s_beac), (rule.at(4) - .06, s_switch), (rule.at(11) - .08, s_notme), (zero.t0 - .05, s_zerof), (zero.at(4) - .06, s_hole), (zero.at(7) - .08, s_over), (yell.t0 - .05, s_yell), (yell.at(3) - .08, s_myth), (hello.t0 - .05, s_hello), (alive.t0 - .06, s_alive),
         (dog.t0 - .06, s_dogin), (dog.at(6) - .06, s_dogrun), (dog.at(11) - .06, s_dogsit), (dog.at(15) - .08, s_good), (photo.t0 - .05, s_pic), (photo.at(11) - .08, s_easy), (love.t0 - .05, s_twenty), (love.at(15) - .08, s_lucky),
         (sun.t0 - .06, s_sun), (sun.at(5) - .06, s_face), (found.t0 - .05, s_found), (hug.t0 - .05, s_cheer), (hug.at(2) - .06, s_hug), (end.t0 - .05, s_end)]
START = {f.__name__: a for a, f in SHOTS}
STARTS = [a for a, _ in SHOTS] + [TOTAL]
DAY = {'s_face', 's_found', 's_cheer', 's_hug', 's_end'}

def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; SUNNY[0] = 1.0 if f.__name__ in ('s_cheer', 's_hug', 's_end') else 0.0
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore()
    if f is not s_title: night_clock(c, CLOCK(t), M0, M1, 1 - ramp(t, FLASH - .10, FLASH))
    draw_caption(c, CH, t, CAP_Y)

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/ep18_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
