"""Episode 30. The wind stops in the middle of a blizzard, because the tent is under the snow. He does all of it by the book, also the ribbon on a stick. At 2:40 it is quiet again, the roof hangs low, and it has toes. Above him is a tent, and above that one is a tent. Everybody saw the ribbon. Facts: facts_ep30.md
python3 ep30.py sheet 0.. | at out.jpg 1.2 3 | render out.mp4 a b | shots"""
import sys
from assets_tent import *
from assets_moose import from_behind
from assets_tide import him29, pair29

PLAN = [('hook', .20, .18), ('under', .05, .20), ('title', .10, .36), ('air', .05, .22), ('dig', .05, .15), ('mark', .05, .34), ('book', .05, .48), ('two', .10, .16), ('back', .38, .62), ('toes', .08, .85), ('up', .05, .62), ('doug', 1.02, .42), ('sun', 4.05, .55), ('why', .15, .36), ('far', .28, 1.25)]
L, TOTAL = timeline('ep30', PLAN); TOTAL = round(TOTAL * 30) / 30; CH = caption_chunks(L); hook, under, title, air, dig, mark, book, two, back, toes, up, doug, sun, why, far = [L[k] for k, _, _ in PLAN]
SAY['doug'] = SAY['doug2'] = rgb('8FE6A8'); SAY['far'] = rgb('FF9EC4'); CH = [ch for ch in CH if ch['key'] != 'title']
RISE = doug.t1 + .34; TT = [RISE + .42 + .62 * i for i in range(5)]      # when the camera is at each of the five tents above Doug
M0, M1 = 1432, 1911      # 11:52 PM, 7:51 AM: January 9 in the Cascades
CLOCK = clock([(0, 1431), (hook.at(9), 1432), (under.t1, 1433), (title.t1, 1434), (air.t1, 1437), (dig.t0, 1438), (dig.t1, 1453), (mark.t1, 1472), (book.t1, 1480), (two.t0 - .02, 1481), (two.t0, 1600), (back.t1, 1601), (toes.t1, 1604), (up.t0, 1605), (up.at(10), 1613), (up.at(14), 1652), (up.t1, 1655), (RISE, 1658), (TT[4], 1870), (sun.t0 - .10, 1911), (sun.t1, 1919), (TOTAL, 1931)])
_now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def here(x): return x - START[_now[0]]
def lm(t, a, b, k=1.0): return k * math.exp(-(t - a) * b) if t > a else 0
# ---------------- the storm stops ----------------
def s_storm(c, t, u, d):
    """A blizzard, from inside. And then nothing, in the middle of it."""
    q = on(hook, 9) - .05; g = 1.0 if u < q else math.exp(-(u - q) * 9); k = ease(ramp(u, q, q + .5)); roof = [(x, y + g * (20 * math.sin(x * .013 + t * 21) + 13 * math.sin(x * .031 - t * 33))) for x, y in cloth30(base=lerp(440, 500, k), sag=lerp(40, 120, k))]
    with Cam(c, lerp(1.06, 1.0, ease(u / d)), 540, 960, dx=g * 7 * math.sin(t * 47), dy=g * 6 * math.sin(t * 53)):
        inside30(c, t, roof, lit=.95, shake_=g, lampx=850)
        for i, ch in enumerate('WHOOOOOSH'):      # the wind, as letters. When it stops they fall down
            x = (1180 - i * -118 - 980 * min(u, q)) % 1500 - 210; y = 706 + 34 * math.sin(i * .9 + t * 11) * g; v = max(0, u - q - .012 * i); fl = 1396 + 16 * (i % 3); y = min(fl, y + 2300 * v * v); ro = (.10 * math.sin(i + t * 9) * g + (.5 * math.sin(i * 2.4) if y >= fl else 1.2 * v * math.sin(i * 2.4))); c.save(); c.translate(x, y); c.rotate(ro); a = clamp(1.6 - 2.0 * max(0, u - q - .5)); c.push_group(); text(c, ch, 0, 40, 132, 'x' and rgb('CFE0FF'), stroke=13); c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
        bagman30(c, 440, 1040, 160, t, hands=((-.98, -.62), (.80, 1.92)) if u < q + .28 else ((-.80, 1.92), (.80, 1.92)), bends=(-1, -1) if u < q + .28 else (1, -1), mood='scared' if u < q + .12 else 'calm', look=(.4 * math.sin(t * 5) * g, -.8), tilt=.04 * math.sin(t * 17) * g)
    vignette(c, .34)
def s_sleep(c, t, u, d):
    """Finally. And then the narrator says no."""
    q = on(hook, 11) - .05; w = u > q; roof = cloth30(base=500, sag=130); sink = ease(ramp(u, 0, q)) * (1 - ease(ramp(u, q, q + .10)))
    with Cam(c, lerp(1.0, 1.05, ease(u / d)) + lm(u, q, 7, .06), 540, 900):
        inside30(c, t, roof, lit=.9, lampx=900); bagman30(c, 500, 960 + 46 * sink, 214, t, mood='shock' if w else 'happy', tilt=.13 * sink, look=(0, -.1), spark=None, hands=((-.80, 1.85), (.80, 1.85))); flakes30(c, t, 5, 200, 900, 560, 1100, 4, 90, .8, 7)
    vignette(c, .36)
# ---------------- under it ----------------
def deep30(c, t, top, w=560, x=540, him=True, gale=1.0, depth=742, look=(0, -.8), mood='calm', lit=1.0, press=.32):
    """The storm, the snow, and at the bottom of it a small yellow lamp with him in it. top: where the surface is on the picture."""
    if top > -80: stormsky30(c, t, max(0, top + 60), gale)
    snowcut30(c, top); y = top + depth; r = w * .078
    dome30(c, x, y, w, w * .58, YEL, t, press=press, sag=.07, lit=lit, who=lambda c: (bagman30(c, -w * .07, -r * 3.7, r, t, look=look, mood=mood), lamp30(c, w * .22, -w * .37, w * .10, t, 1.0, 200)))
def s_under(c, t, u, d):
    """The storm is still there. He is not in it any more."""
    q = under.words[3][2] - START['s_under'] - .10; k = ease(ramp(u, q, q + .56)); top = lerp(1590, 470, k)
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 960): deep30(c, t, top, gale=1.15)
    vignette(c, .30)
def s_title(c, t, u, d):
    with Cam(c, lerp(1.05, 1.12, u / d), 540, 1100): deep30(c, t, 500)
    wash(c, (.03, .03, .14), .34); (title_words(c, u - .04, 640) if u > .04 else None); vignette(c, .42)
# ---------------- the book ----------------
def s_vent(c, t, u, d):
    """He pokes at it, to see. Now he sees."""
    q = on(air, 2) + .05; roof = cloth30(base=560, sag=170, mid=690, wide=330); f = u - q
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 560, 860, dx=lm(u, q + .22, 12, 9) * math.sin(u * 70)):
        inside30(c, t, roof, lit=.95, lampx=170, door=False, relief=lambda c: (c.save(), c.translate(690, 520), c.scale(1, .62), vent30(c, 0, 0, 196, plug=1.0), c.restore())); h = ease(ramp(u, q - .32, q)) * (1 - ease(ramp(u, q + .30, q + .50))); hit = f > .20
        bagman30(c, 420, 1050, 165, t, mood='calm' if not hit else 'cross', look=(.9, -1) if not hit else (0, .1), blink=1 if .18 < f < .42 else 0, hands=((-.80, 1.92), (lerp(.80, 1.42, h), lerp(1.92, -1.55, h))), bends=(1, -1 if h < .3 else 1))
        if f > 0:
            R = random.Random(8)
            for i in range(26): v = max(0, f - R.uniform(0, .16)); x = 690 + R.uniform(-120, 90) - 520 * v * R.uniform(.5, 1); y = 640 + 2100 * v * v; (oval(c, x, y, R.uniform(10, 30), R.uniform(8, 22), i), fill_stroke(c, rgb('E6EDFF'), 5)) if v > 0 and y < 1500 else None
        if hit: snowcap30(c, 420, 1050, 165, out_back(ramp(f, .20, .32), 1.6))
    vignette(c, .32)
def airarrow30(c, x, y, l, k=1.0, a=1.0):
    P = [(x + 16 * math.sin(i * .9), y + l * i / 12) for i in range(13)]; line(c, P, 34 * k, INK, a); line(c, P, 19 * k, rgb('9FF0FF'), a); X, Y = P[-1]; poly(c, [(X - 40 * k, Y - 6), (X + 40 * k, Y - 6), (X, Y + 48 * k)]); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*INK, a); c.set_line_width(16 * k); c.stroke_preserve(); c.set_source_rgba(*rgb('9FF0FF'), a); c.fill()
def s_noair(c, t, u, d):
    """Fresh air wants to come in."""
    k = clamp(u / d); top = 330
    with Cam(c, lerp(1.0, 1.06, ease(k)), 540, 900):
        stormsky30(c, t, top + 60); snowcut30(c, top); w = 1240; dome30(c, 540, 1600, w, 800, YEL, t, press=.30, sag=.05, who=lambda c: bagman30(c, 0, -510, 100, t, look=(0, -1), mood='scared' if u > .5 else 'calm', hands=((-.8, 1.92), (.8, 1.92))))
        rr(c, 478, 818, 124, 40, 16); fill_stroke(c, rgb('FFD98A'), 13)
        for i, x in enumerate((170, 355, 540, 725, 910)): p = clamp(u * 2.6 - .10 * i); b = 26 * math.exp(-max(0, u - .42 - .04 * i) * 6) * math.sin(max(0, u - .42 - .04 * i) * 34); y = lerp(60, 400 + 40 * (i % 2), out_cubic(p)) + b; airarrow30(c, x, y, 170); (text(c, 'AIR', x, y - 26, 58, rgb('9FF0FF'), stroke=9) if i % 2 == 0 else None)
    vignette(c, .28)
def lighter30(c, x, y, s, on_=1.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); rr(c, -.22, -.10, .44, .95, .08); fill_stroke(c, rgb('9A78E0'), .09); rr(c, -.24, -.34, .48, .28, .05); fill_stroke(c, rgb('C9D0EE'), .08); (path(c, ('M', -.10, -.36), ('C', -.24, -.66, -.04, -.80, 0, -1.12 - .06 * math.sin(t * 30)), ('C', .06, -.80, .24, -.66, .10, -.36), 'Z'), fill_stroke(c, SUN, .07), glow(c, 0, -.7, 1.3, SUN, .6)) if on_ > .3 else None; c.restore()
def s_stove(c, t, u, d):
    """He is cold, and there is the stove."""
    q = on(air, 14) - .06; roof = cloth30(base=520, sag=120); x = u > q; h = ease(ramp(u, .05, q - .05)) - .55 * ease(ramp(u, q + .02, q + .25))
    with Cam(c, lerp(1.0, 1.07, ease(u / d)), 600, 980, dx=lm(u, q, 12, 11) * math.sin(u * 80)):
        inside30(c, t, roof, lit=.95, lampx=900, door=False); stove30(c, 756, 1252, 470, t, 0); bagman30(c, 300, 960, 150, t, mood='smug' if not x else 'sad', look=(.9, .5), hands=((-.80, 1.92), (lerp(.9, 1.62, h), lerp(1.9, 1.30, h)))); lighter30(c, 300 + 150 * lerp(.9, 1.62, h) + 48, 960 + 150 * lerp(1.9, 1.30, h) - 62, 92, 1 if u < q + .06 else 0, t)
        if x: cross_(c, 756, 1010, 190, u - q)
    vignette(c, .32)
def s_co(c, t, u, d):
    """What it would do. He tries to smell it. With what?"""
    q = on(air, 22) - .10; roof = cloth30(base=500, sag=90); k = clamp(u / (d * .6)); n = ease(ramp(u, q - .14, q + .06))
    with Cam(c, lerp(1.0, 1.06, ease(u / d)) + lm(u, q, 6, .03), 480, 900):
        inside30(c, t, roof, lit=.62, lampx=930, door=False, dark='2A1C55'); stove30(c, 850, 1252, 380, t, 1)
        for i, (x0, y0, x1, y1, r) in enumerate(((850, 830, 880, 600, 116), (850, 840, 170, 700, 112), (850, 850, 930, 520, 96), (850, 850, 130, 1040, 104), (850, 850, 470, 560, 100))): v = clamp(u * 1.5 - .16 * i); (co30(c, lerp(x0, x1, ease(v)), lerp(y0, y1, ease(v)) + 10 * math.sin(t * 2 + i), r * lerp(.3, 1, v), t + i, clamp(v * 3), seed=i) if v > 0 else None)
        bagman30(c, 440, 980, 182, t, mood='calm' if u < q else 'sad', look=(0, .95 * n), hands=((-.80, 1.92), (lerp(.80, .10, n), lerp(1.92, .42, n))), bends=(1, -1), blink=1 if q + .42 < u < q + .52 else 0)
        if u > q + .08: soundword(c, '?', 672, 690, 190, SUN, u - q - .08, 2.0, 0, -20, .12, .10)
    c.save(); c.set_dash([46, 34]); rr(c, 26, 26, W - 52, H - 52, 60); c.set_source_rgba(*rgb('D9CBFF'), .85); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.set_dash([]); c.restore(); vignette(c, .34, (.08, .03, .18))
# ---------------- outside ----------------
def doorway30(c, t, roof, fn, lit=.9, col=YEL, floor=1560):
    """Inside, with the door open: fn(c) paints what is in the arch."""
    inside30(c, t, roof, lit=lit, col=col, lampx=930, door=False, floor=floor); D = lambda: (c.new_path(), c.move_to(190, floor), c.curve_to(200, 1060, 350, 760, 540, 750), c.curve_to(730, 760, 880, 1060, 890, floor), c.close_path()); c.save(); D(); c.clip(); fn(c); c.restore(); D(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*INK); c.set_line_width(34); c.stroke_preserve(); c.set_source_rgb(*mix(col_(col), (1, 1, 1), .35)); c.set_line_width(14); c.stroke()
def wallsnow30(c, seed=3, hole=0.0, t=0.0):
    """A door full of snow. One can still see the zipper in it."""
    c.rectangle(0, 600, W, 1300); lgrad(c, 0, 740, 0, 1560, ((0, '8FA4EA'), (.5, 'B9C8FA'), (1, 'E2EAFF'))); c.fill(); R = random.Random(seed)
    for i in range(9): y = 800 + 86 * i; line(c, [(x, y + 10 * math.sin(x / 90 + i)) for x in range(140, 940, 30)], 9, rgb('7F94DE'), .30)
    for i in range(34): c.new_path(); c.arc(R.uniform(180, 900), R.uniform(760, 1540), R.uniform(3, 8), 0, 7); fillc(c, (1, 1, 1), R.uniform(.3, .8))
    P = [(lerp(262, 540, ease(i / 14)), 1560 - 740 * math.sin(math.pi / 2 * i / 14)) for i in range(15)]; line(c, P, 12, rgb('6A80D2'), .7); c.set_dash([10, 12]); line(c, [(x + 8, y) for x, y in P], 6, rgb('DDE6FF'), .9); c.set_dash([])
    if hole > .01: h = [(540 + 300 * hole * math.cos(a) * (1 + .10 * math.sin(a * 5)), 1010 + 250 * hole * math.sin(a) * (1 + .10 * math.cos(a * 4))) for a in [i * math.pi / 14 for i in range(28)]]; c.save(); poly(c, h); c.clip(); stormsky30(c, t, 1500); c.restore(); poly(c, h); c.set_source_rgb(*INK); c.set_line_width(13); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def s_out(c, t, u, d):
    """The way out is a wall. He has a shovel."""
    q = .42; roof = cloth30(base=520, sag=130); k = out_back(ramp(u, q, q + .16), 1.4); th = ease(ramp(u, q - .18, q)); sh = lm(u, q, 11, 13)
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 1040, dx=sh * math.sin(u * 70)):
        doorway30(c, t, roof, lambda c: wallsnow30(c, 3, k, t)); (clods30(c, q, u, 540, 1010, 16, 5, 1.3, 1100, 620) if u > q else None); shovel30(c, 540, lerp(1130, 960, th), 600, math.pi + .62, 1.0); 
        for i, (x0, y0, x1, y1) in enumerate(((384, 1460, 360, lerp(1200, 1010, th)), (656, 1460, 700, lerp(1130, 930, th)))): P = [(x0, y0), (x0 + (-60, 60)[i], (y0 + y1) / 2 + 30), (x1, y1)]; line(c, P, 90, INK); line(c, P, 60, TEAL); c.new_path(); c.arc(x1, y1, 42, 0, 7); fill_stroke(c, EMBER, 15)
        from_behind(c, 520, 1190, 150, t, lit=.95, tilt=-.05); bow(c, 520, 1190 + 225, 76, t, .3, 1)
    vignette(c, .32)
def outside30(c, t, bury=.4, pole=1.0, gale=1.0, tent=(690, 1130, 640), glow_=.7, dy=0.0, ribbon=1.0, px=232, flap=1.0):
    stormsky30(c, t, 1010, gale); poly(c, [(-300, 1010), (-60, 860), (140, 930), (330, 800), (520, 920), (760, 760), (980, 900), (1400, 820), (1400, 1100), (-300, 1100)]); fillc(c, '2A3872'); snowfield30(c, t, 990, tod='night'); x, y, s = tent; tentout30(c, x, y, s, t, flap=flap, bury=bury, glow_=glow_); cap30(c, x, y - s * .60, s * .72 * (.7 + .3 * bury)); (pole30(c, px, 1236, 560, t, .03, 1, ribbon, 1.0, .26) if pole > .5 else None)
def s_dig(c, t, u, d):
    """And out it comes."""
    P = .50; ph = (u % P) / P; n = int(u / P); a = ease(ramp(ph, 0, .42)); b = ease(ramp(ph, .42, .72)); z = a * (1 - b); bury = lerp(.95, .30, ease(clamp(u / d)))
    with Cam(c, lerp(1.06, 1.0, ease(u / d)), 540, 1050):
        outside30(c, t, bury, pole=0); X, Y = 300, 1262; load = 1 if .30 < ph < .60 else 0; hx, hy = lerp(.20, .08, z) + .06 * b, lerp(.20, .02, z); him29(c, X, Y, 600, t, 'old', feet=((-.13, 0), (.11, 0)), hands=((hx - .16, hy + .02), (hx, hy)), lean=lerp(.34, -.06, z), mood='cross', look=(.8, .4 - .8 * z))
        sx, sy = X + 600 * (.18 + .10 * (1 - z)), Y - 600 * lerp(.30, .46, z); shovel30(c, sx, sy, 380, lerp(-.95, -2.0, z) - .8 * b * (1 - ramp(ph, .72, 1)), 1.0, load)
        for i in range(n + 1): clods30(c, i * P + .30, u, X + 260, Y - 330, 12, 11 + i, 1.2, 900, 560)
        snow(c, t, 1.5, .5, .75, (1, 2))
    vignette(c, .34)
def s_mark(c, t, u, d):
    """He ties a red ribbon on a stick, the way somebody else does it."""
    q = on(mark, 5) - .08; k = out_back(ramp(u, q - .10, q + .14), 2.2); p = ease(ramp(u, .1, q)); w = lm(u, q, 5, .05)
    with Cam(c, lerp(1.0, 1.08, ease(u / d)) + w * .6, 640, 860):
        stormsky30(c, t, 1300); snowfield30(c, t, 1240, tod='night'); tentout30(c, 1010, 1300, 520, t, flap=1, bury=.25, glow_=.8); snow(c, t, 1.4, .5, .7, (0, 1)); X, Y = 660, 1620; pole30(c, X, Y, 1290, t, .0, 1, 0); yb = Y - 1290 * .74; s_ = 300
        if k > .03: glow(c, X, yb, 420, rgb('FF6A6A'), .35 * k); bow(c, X, yb, s_ * k, t, 1.0, 1.0); [ribbon_wave(c, X, yb + 14 + 34 * j, s_ * l * k, 44, t, .8, RIB, .30, ph, 14) for j, (l, ph) in enumerate(((1.7, 0), (1.3, 1.4)))]
        else: a = p; [line(c, [(X, yb), (X + j * (150 - 40 * a), yb + 60 * (1 - a) + 20), (X + j * (190 - 30 * a), yb + 150 - 60 * a)], 46, INK) or line(c, [(X, yb), (X + j * (150 - 40 * a), yb + 60 * (1 - a) + 20), (X + j * (190 - 30 * a), yb + 150 - 60 * a)], 30, RIB) for j in (-1, 1)]
        r = 170; x, y = 330, 1130; sp = 1 - .55 * ramp(u, q + .3, q + .6)
        for j in (0, 1): tx, ty = (X - 170 * sp * (1 if k < .05 else 1.15), yb + 70) if j == 0 else (X + 150 * sp, yb + 96); x0 = x + (-r * .9, r * .95)[j]; P = [(x0, y + r * 1.75), (x0 + (40, 190)[j], y + r * (.55, 1.1)[j]), (tx, ty)]; line(c, P, r * .60, INK); line(c, P, r * .40, TEAL); c.new_path(); c.arc(tx, ty, r * .30, 0, 7); fill_stroke(c, EMBER, r * .10)
        from_behind(c, x, y, r, t, lit=.95, tilt=.08); bow(c, x, y + r * 1.5, r * .52, t, .7, 1)
    vignette(c, .32)
def s_spot(c, t, u, d):
    """One can hardly see the tent any more. One can see the ribbon."""
    k = ease(clamp(u / (d * .75)))
    with Cam(c, lerp(1.0, 1.05, k), 400, 900):
        outside30(c, t, .22, pole=0, gale=1.2); him29(c, 470, 1262, 470, t, 'old', facing=-1, mood='smug', look=(-.8, -.4), hands=((-.17, .15), (.13, .13))); wash(c, (.74, .81, 1), .60 * k); pole30(c, 214, 1240, 640, t, .02, 1, 1, 1.1, .32); glow(c, 214, 770, 330, rgb('FF5A5A'), .30 * k); snow(c, t, 1.6, .5, .8, (1, 2))
    vignette(c, .28)
# ---------------- by the book ----------------
def s_crawl(c, t, u, d):
    """In, zip, warm."""
    k = out_back(ramp(u, .08, .42), 1.5); roof = cloth30(base=440, sag=60)
    with Cam(c, lerp(1.06, 1.0, ease(u / d)), 540, 960):
        inside30(c, t, roof, lit=1.0, lampx=850, things=lambda c: pair29(c, 880, 1540, 170, 1, 1, t)); c.save(); c.rectangle(-200, -200, W + 400, H + 400); c.clip(); y = lerp(1560, 1030, k); bagman30(c, 470, y, 165, t, mood='happy', hands=((-.80, 1.92), (.80, 1.92)), tilt=.04 * math.sin(t * 9) * (1 - k)); snowcap30(c, 470, y, 165, 1.0, .04 * math.sin(t * 9) * (1 - k)); c.restore(); clods30(c, .22, u, 470, 800, 9, 7, .8, 600, 420)
    vignette(c, .28)
def s_book(c, t, u, d):
    """Four out of four."""
    q = on(book, 5) - .04; roof = cloth30(base=430, sag=40); T_ = [clamp((u - q - .24 * i) / .16) for i in range(4)]
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 620, 860): inside30(c, t, roof, lit=1.0, lampx=130, door=False); bagman30(c, 262, 1060, 138, t, mood='smug', look=(.9, -.4), hands=((-1.30, .30), (1.30, .30)), bends=(-1, 1)); z = out_back(ramp(u, 0, .2), 1.4); c.save(); c.translate(744, 770); c.scale(max(.05, z), max(.05, z)); book30(c, 0, 0, 520, T_, .05, t); c.restore()
    vignette(c, .26)
# ---------------- 2:40 ----------------
def s_two(c, t, u, d):
    """He sleeps. The storm does not say anything."""
    q = on(two, 1) - .05; o = u > q; roof = cloth30(base=560, sag=250, wide=300)
    with Cam(c, lerp(1.0, 1.07, ease(u / d)), 500, 960):
        inside30(c, t, roof, lit=.62, lampx=900, things=lambda c: pair29(c, 900, 1540, 160, .7, 1, t)); y = 1130; bagman30(c, 470, y, 160, t, mood='tired' if o else 'calm', blink=0 if o else 1, tilt=.22 * (1 - ease(ramp(u, q, q + .3))), look=(0, 0) if u < q + .45 else (0, -1), k=.8)
        if not o: v = (t * .8) % 1; text(c, 'z', 640 + 30 * v, 900 - 90 * v, 70 + 30 * v, PAPER, stroke=8)
    vignette(c, .44)
def pushroof(sag, w=300, base=520): return cloth30(base=base, sag=sag, wide=w, mid=500)
RP = 138
def s_push(c, t, u, d):
    """Up with it."""
    q = on(two, 9) - .06; k = ease(ramp(u, q, q + .34)); h = ease(ramp(u, q - .40, q - .06)); sag = lerp(330, 40, k); roof = pushroof(sag); y = 1080 - 40 * k; f = lambda o: (yat30(roof, 500 + o * RP) + 30 - y) / RP
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 500, 960, dx=3 * math.sin(t * 60) * (q < u < q + .34)):
        inside30(c, t, roof, lit=.78, lampx=910); bagman30(c, 500, y, RP, t, mood='calm' if u < q else 'cross', look=(0, -1), hands=((lerp(-.80, -1.22, h), lerp(1.92, f(-1.22), h)), (lerp(.80, 1.22, h), lerp(1.92, f(1.22), h))), bends=(1, -1))
    vignette(c, .40)
def s_back(c, t, u, d):
    """And down again. And further."""
    q = on(back, 1) - .10; k = ease(ramp(u, q, q + .50)); sag = lerp(40, 404, k) + 10 * math.sin(max(0, u - q - .5) * 3); roof = pushroof(sag, 330); yr = yat30(roof, 500) + 22; sq = 1 - .22 * k; y = lerp(1040, 1112, k); f = lambda o: (yat30(roof, 500 + o * RP) + 30 - y) / RP
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 500, 1000):
        inside30(c, t, roof, lit=.78, lampx=930); c.save(); by = y + RP * 2.2; c.translate(500, by); c.scale(1 + .10 * k, sq); c.translate(-500, -by); bagman30(c, 500, y, RP, t, mood='cross' if u < q else 'shock', look=(0, -1) if u < q + 1.0 else (0, 0), hands=((-1.22, lerp(f(-1.22), .10, k)), (1.22, lerp(f(1.22), .10, k))), bends=(1, -1), blink=1 if q + 1.12 < u < q + 1.24 else 0); c.restore()
    vignette(c, .40)
# ---------------- snow does not do that ----------------
def underbody(c, t, pose, br=0.0, dx=0.0, sag=290, him=(420, 1068, 122), lit=.95, **f):
    roof = cloth30(base=510, sag=sag + 34 * br, wide=360, mid=520 + dx * .6); inside30(c, t, roof, lit=lit, lampx=935, cord=120, relief=lambda c: relief30(c, lie30(500 + dx, 476 + 16 * br, 800, pose, br, 1.24), (-60, 40, 1140, 1000), light=(.50, .62, .62), k=1.0)); x, y, r = him; bagman30(c, x, y, r, t, **f)
def s_roll(c, t, u, d):
    """Snow turns over in its sleep."""
    a = on(toes, 2) - .12; k = ease(ramp(u, a, a + .62)); p = 2 * k
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 760, dy=5 * math.sin(u * 40) * math.sin(math.pi * k)): underbody(c, t, p, 0, 80 * k, 280 + 50 * math.sin(math.pi * k), mood='scared', look=(lerp(-.5, .6, k), -1), tilt=lerp(-.05, .06, k))
    vignette(c, .36)
def snorebreath(t): return .5 - .5 * math.cos(2 * math.pi * (t - toes.at(4)) / 1.40)
def s_snore(c, t, u, d):
    """It is a deep sleeper."""
    b = snorebreath(t)
    with Cam(c, lerp(1.05, 1.10, ease(u / d)), 540, 800):
        underbody(c, t, 2.0, b, 80, 280, mood='tired', look=(0, -1), him=(420, 1068 + 18 * b, 122))
        for i in range(3): v = clamp((u - .10 - .26 * i) / 1.0); (c.save(), c.translate(300 - 78 * i - 20 * v, 640 - 92 * i - 50 * v), c.rotate(-.08 - .06 * i), c.push_group(), text(c, 'Z', 0, 0, 104 + 30 * i, rgb('FFE39A'), stroke=13), c.pop_group_to_source(), c.paint_with_alpha(math.sin(math.pi * clamp(v * .75 + .12)) ** .6), c.restore()) if 0 < v < 1 else None
    vignette(c, .36)
def s_toes(c, t, u, d):
    """No."""
    a, q = on(toes, 9) - .20, on(toes, 11) - .06; k = ease(ramp(u, a, a + .34)); w = clamp((u - q) / .15)
    with Cam(c, lerp(1.0, 1.05, ease(u / d)) + lm(u, q, 6, .05), 540, 760):
        roof = cloth30(base=530, sag=lerp(60, 170, k), wide=300); inside30(c, t, roof, lit=1.0, lampx=960, cord=130, relief=lambda c: relief30(c, foot30(500, lerp(190, 352, k), 800, u * 1.4, w, .54 * max(.02, k)), (-60, -60, 1140, 900), light=(.42, .74, .62), blur=7.0, steep=1.15, warm=(1, .94, .74)) if k > .02 else None); bagman30(c, 500, 1040, 150, t, mood='shock' if u < q + .30 else 'cross', look=(0, -1), hands=((-.80, 1.92), (.80, 1.92)))
    vignette(c, .30)
# ---------------- up ----------------
def s_solid(c, t, u, d):
    """Knock, knock."""
    q = on(up, 3); roof = cloth30(base=560, sag=190); T_ = (q - .02, q + .24); h = max(lm(u, a, 14) for a in T_)
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 1000, dx=4 * h * math.sin(u * 90)):
        doorway30(c, t, roof, lambda c: wallsnow30(c, 5), lit=.85); r = 150; x, y = 330, 1130; hx, hy = lerp(640, 604, h), lerp(1010, 1024, h); P = [(x + r * .95, y + r * 1.75), (x + r * 1.9, y + r * .9), (hx, hy)]; line(c, P, 90, INK); line(c, P, 60, TEAL); c.new_path(); c.arc(hx, hy, 44, 0, 7); fill_stroke(c, EMBER, 15); from_behind(c, x, y, r, t, lit=.95, tilt=.06); bow(c, x, y + r * 1.5, r * .5, t, .3, 1)
        [soundword(c, 'TOK', (760, 700)[i], (880, 1010)[i], 104, PAPER, u - a, .55, 30, -30, (.10, -.08)[i]) for i, a in enumerate(T_) if u > a]
    vignette(c, .34)
def s_shaft(c, t, u, d):
    """One foot. Two feet. Three."""
    H1 = [on(up, 10) - .06, on(up, 12) - .06, on(up, 14) - .06]; F_ = 430; K = [(0, 0), (H1[0], .92), (H1[0] + .15, 1.0), (H1[1], 1.92), (H1[1] + .15, 2.0), (H1[2], 2.92), (H1[2] + .2, 3.0), (d + 1, 3.12)]
    def pos(v):
        for (a, x), (b, y) in zip(K, K[1:]):
            if v <= b: return lerp(x, y, ease(ramp(v, a, b)))
        return K[-1][1]
    k = pos(u); y0 = 1500; hy = y0 - 640 - k * F_; cam = max(0, (y0 - 640 - hy) - 40); ph = u * 13; X = 560
    c.save(); c.translate(0, cam); snowcut30(c, -3200, -cam - 60, -cam + H + 60, rim=False); R = random.Random(12); dome30(c, 500, y0 + 610, 980, 640, YEL, t, press=.5, sag=.02); top = hy - 400
    tun = [(X - 205 + 14 * math.sin(y * .021) + 9 * math.sin(y * .057), y) for y in range(int(y0) + 6, int(top), -30)] + [(X - 120, top - 34), (X, top - 62), (X + 120, top - 34)] + [(X + 205 + 12 * math.sin(y * .024 + 1) + 9 * math.sin(y * .049), y) for y in range(int(top), int(y0) + 20, 30)]; poly(c, tun, False); c.set_line_join(cairo.LINE_JOIN_ROUND); lgrad(c, 0, y0 + 40, 0, top - 500, ((0, 'F2B84E'), (.20, 'A4744E'), (.55, '3A3F78'), (1, '232C62'))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(17); c.stroke(); c.rectangle(tun[0][0] + 9, y0 - 26, tun[-1][0] - tun[0][0] - 18, 74); fillc(c, 'F2B84E'); glow(c, X, y0, 560, SUN, .36)
    for i in range(3):      # the ruler
        yy = y0 - 640 + 60 - (i + 1) * F_ + F_ * .1; a = H1[i]; z = out_back(ramp(u, a, a + .16), 2.0); line(c, [(150, yy), (330, yy)], 15, INK); line(c, [(154, yy), (326, yy)], 7, PAPER); (c.save(), c.translate(176, yy - 74), c.scale(z, z), text(c, f'{i + 1} FT', 0, 30, 104, SUN, stroke=13), c.restore()) if z > .03 else None
    line(c, [(338, y0), (338, y0 - 3.7 * F_)], 12, INK); line(c, [(338, y0), (338, y0 - 3.7 * F_)], 5, PAPER); [line(c, [(338, y0 - 450 - j * F_ / 4), (306, y0 - 450 - j * F_ / 4)], 7, PAPER) for j in range(13)]
    w = math.sin(ph); SUNNY[0] = 0; him29(c, X - 20, hy + 300, 560, t, 'old', feet=((-.20, -.05 - .06 * w), (.24, -.05 + .06 * w)), hands=((.20, -.10 - .05 * w), (.24, -.28 - .05 * w)), mood='cross', look=(.3, -1), lean=-.05); shovel30(c, X + 134, hy - 210 - 30 * w, 330, math.pi - .10, 1, .8 if w > 0 else 0)
    for i in range(34): v = (R.random() + t * R.uniform(.9, 1.5)) % 1; x, y = X + R.uniform(-170, 170), top + 1500 * v * v; oval(c, x, y, R.uniform(7, 24), R.uniform(6, 18), i); fill_stroke(c, rgb('DCE5FF'), 5)
    c.restore(); vignette(c, .36)
def ceiling30(c, t, open_=0.0, k=0.0, light=1.0, sky=None):
    """Up the hole: walls of snow, and where the sky should be, a green cloth with a zipper."""
    c.set_source_rgb(*rgb('1C2660')); c.paint(); cx, cy = 560, 780
    for i, (r, col) in enumerate(((1500, '26327A'), (1120, '33439A'), (880, '4559B4'), (690, '5C72CC'))): poly(c, [(cx + r * (1 + .05 * math.sin(a * 5 + i) + .03 * math.sin(a * 9 + i * 2)) * math.cos(a), cy + r * .98 * (1 + .05 * math.sin(a * 4 + i)) * math.sin(a)) for a in [j * math.pi / 32 for j in range(64)]]); fillc(c, col); [line(c, [(cx + (r + 26 * j) * math.cos(a0 + .25 * q), cy + (r + 26 * j) * .98 * math.sin(a0 + .25 * q)) for q in range(4)], 8, rgb('AEBFF6'), .28) for j in range(3) for a0 in (i, i + 2.2, i + 4.1)]
    hole = lambda: poly(c, [(cx + 520 * (1 + .04 * math.sin(a * 6) + .025 * math.sin(a * 11)) * math.cos(a), cy + 500 * (1 + .04 * math.sin(a * 5 + 1)) * math.sin(a)) for a in [j * math.pi / 32 for j in range(64)]]); c.save(); hole(); c.clip(); g = cairo.RadialGradient(cx - 120, cy + 260, 30, cx, cy, 720); C = rgb(GRN); [g.add_color_stop_rgb(p, *q) for p, q in ((0, mix(C, (1, 1, .8), .42 * light)), (.5, mix(C, INK, .10)), (1, mix(C, INK, .52)))]; c.set_source(g); c.paint(); [line(c, [(cx - 600 + 170 * i, cy - 560), (cx - 660 + 190 * i, cy + 560)], 9, INK, .20) for i in range(8)]
    P = [(lerp(120, 1000, i / 24), 740 + 60 * math.sin(math.pi * i / 24) - 70 * i / 24) for i in range(25)]
    if open_ > .01:
        n = max(2, int(1 + 24 * open_)); Q = P[:n]; hh = lambda i: 150 * math.sin(math.pi * clamp(i / max(1, n - 1))) ** .8 * open_; U, D = [(x, y - hh(i)) for i, (x, y) in enumerate(Q)], [(x, y + hh(i) * 1.1) for i, (x, y) in enumerate(Q)]; poly(c, U + D[::-1]); lgrad(c, 0, 560, 0, 960, ((0, 'FFF3C4'), (1, 'FFC85A'))); c.fill(); glow(c, Q[n // 2][0], Q[n // 2][1], 520, SUN_L, .55 * open_); zip30(c, U, 0, 24, pull=False); zip30(c, D, 0, 24, pull=False); zip30(c, P[n - 1:], 0, 30) if n < 25 else None
    else: zip30(c, P, 0, 30)
    if sky is not None and sky < 1:      # what he thinks he will see
        c.save(); c.translate(0, 1250 * sky * sky); c.rotate(.10 * sky); hole(); c.clip(); c.set_source_rgb(*rgb('10174A')); c.paint(); R = random.Random(2); [(c.new_path(), c.arc(R.uniform(60, 1060), R.uniform(290, 1290), R.uniform(3, 8) * (1 + .3 * math.sin(t * 5 + i)), 0, 7), fillc(c, (1, 1, .92), R.uniform(.5, 1))) for i in range(46)]; moon(c, 800, 560, 74); hole(); c.set_dash([44, 30]); c.set_source_rgb(*PAPER); c.set_line_width(22); c.stroke(); c.set_dash([]); text(c, 'SKY', 470, 830, 210, PAPER, stroke=18); c.restore()
    c.restore(); hole(); c.set_source_rgb(*INK); c.set_line_width(20); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); return P
def s_zip(c, t, u, d):
    """No stars. A zipper."""
    q, o = on(up, 23) - .10, here(up.t1) + .10; k = clamp((u - o) / .55); h = ease(ramp(u, q - .3, q + .1))
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 560, 800):
        P = ceiling30(c, t, ease(k), sky=ramp(u, on(up, 21) - .16, on(up, 21) + .16)); i = ease(k) * 24; j = min(23, int(i)); X, Y = lerp(P[j][0], P[j + 1][0], i - j), lerp(P[j][1], P[j + 1][1], i - j); hx, hy = lerp(-60, X + 6, h), lerp(1500, Y + 92, h); A_ = [(330, 2060), (hx * .55 + 40, hy + 460), (hx, hy)]; line(c, A_, 150, INK); line(c, A_, 104, TEAL); c.new_path(); c.arc(hx, hy, 74, 0, 7); fill_stroke(c, EMBER, 24); c.new_path(); c.arc(hx - 40, hy - 40, 30, 0, 7); fill_stroke(c, EMBER, 18); r = 168; path(c, ('M', 250, 2100), ('C', 260, 1900, 400, 1830, 560, 1826), ('C', 730, 1830, 860, 1900, 880, 2100), 'Z'); fill_stroke(c, TEAL, 20); head(c, 566, 1660, r, face=False, halo=False, tilt=-.10)
        flakes30(c, t, 7, 200, 900, 500, 1500, 6, 340, .9, 9)
    vignette(c, .40)
# ---------------- Doug ----------------
def s_doug(c, t, u, d):
    """A man in a night cap, and he is scared."""
    a = here(doug.t0) - .92; k = out_back(ramp(u, .02, .24), 1.6); h = ease(ramp(u, a, a + .12)) * (1 - ease(ramp(u, here(doug.t0) - .16, here(doug.t0) + .02))); lk = here(doug.t0) + .05; g = ease(ramp(u, lk, lk + .3)); FL = 1230
    with Cam(c, lerp(1.0, 1.07, ease(u / d)), 500, 860):
        roof = cloth30(base=430, sag=170, wide=330, mid=620); inside30(c, t, roof, lit=.95, col=GRN, lampx=930, floor=FL, door=False, cord=118); oval(c, 770, FL + 96, 236, 74); fillc(c, '16204E'); c.set_source_rgb(*INK); c.set_line_width(14); oval(c, 770, FL + 96, 236, 74); c.stroke()
        c.save(); c.rectangle(300, -200, 940, FL + 296); c.new_sub_path(); c.save(); c.translate(770, FL + 96); c.scale(222, 62); c.arc(0, 0, 1, 0, math.pi); c.restore(); c.close_path(); c.clip(); bust(c, 770, lerp(1500, 1096, k), 128, t, pack=False, halo=False, mood='shock' if g < .5 else 'scared', look=(-.8 * (1 - g), lerp(-.2, -1, g)), hands=(None, None)); snowcap30(c, 770, lerp(1500, 1096, k), 128, 1.0); c.restore(); rim_ = lambda: (c.new_path(), c.save(), c.translate(770, FL + 96), c.scale(236, 74), c.arc(0, 0, 1, 0, math.pi), c.restore()); rim_(); c.set_source_rgb(*INK); c.set_line_width(32); c.stroke_preserve(); c.set_dash([11, 11]); c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_source_rgb(*PAPER); c.set_line_width(15); c.stroke(); c.set_dash([])
        [(c.new_path(), c.arc(770 + j * 176, FL + 112 + 16, 42, 0, 7), fill_stroke(c, EMBER, 15)) for j in (-1, 1)] if k > .7 else None
        r = 150; X, Y = 300, 850; doug30(c, X, Y, r, t, look=(lerp(.9, .1, g), lerp(.3, -1, g)), hush=h, talk=talk_amt(doug, t), wide=1.0 if u > a - .1 else .0, blink=1 if u < a - .12 else 0, tilt=.03 * math.sin(t * 2)); bagfront30(c, X, Y + 20, r, .95, 1.0, col='B4532A')
        if u > a: soundword(c, 'SHH!', 560, 640, 140, PAPER, u - a, .95, 20, -30, .08, .15)
    vignette(c, .34)
def s_onroof(c, t, u, d):
    """There is."""
    k = ease(clamp(u / d))
    with Cam(c, lerp(1.0, 1.08, k), 540, 700, dy=30 * k):
        roof = cloth30(base=480, sag=250, wide=340, mid=560); inside30(c, t, roof, lit=1.0, col=GRN, lampx=960, cord=110, door=False, relief=lambda c: relief30(c, lie30(560, 430, 720, lerp(.9, 2.0, k), .5 + .5 * math.sin(t * 3), 1.95), (-60, 20, 1140, 940), light=(.50, .62, .62), warm=(.86, 1, .72), dark=(.02, .10, .14))); doug30(c, 300, 1040, 104, t, look=(.6, -1), wide=1, talk=talk_amt(doug, t)); bagfront30(c, 300, 1050, 104, .95, col='B4532A'); bust(c, 730, 1060, 100, t, pack=False, halo=False, mood='scared', look=(-.4, -1), hands=(None, None)); snowcap30(c, 730, 1060, 100)
    vignette(c, .36)
# ---------------- up through everybody ----------------
PITCH, DW, DH, DX = 830, 860, 590, 486
def in_gran(c, t, k): gran30(c, -30, -330, 86, t, look=(0, -1), hush=k, wide=.0)
def in_twins(c, t, k): twin30(c, -150, -320, 80, t, look=(.2, -1), hush=k, side=-1); twin30(c, 130, -320, 80, t, look=(-.2, -1), hush=k, side=1); bagfront30(c, -10, -330, 122, .95, 1.25, 500, 'E4574B')
def in_goat(c, t, k): goat30(c, 170, -300, 76, t, look=(0, -1)); goatman30(c, -140, -330, 84, t, look=(0, -1), hush=k)
def in_yeti(c, t, k): yeti30(c, -10, -318, 100, t, look=(0, -1), hush=k, book=k < .3)
def in_pals(c, t, k): pal30(c, -180, -320, 80, t, 0, look=(.1, -1), hush=k); pal30(c, 170, -320, 80, t, 1, look=(-.1, -1), hush=k)
def in_doug(c, t, k): doug30(c, -190, -320, 80, t, look=(.3, -1), wide=1); bagfront30(c, -190, -310, 80, .95, col='B4532A', floor=500); bust(c, 150, -240, 70, t, pack=False, halo=False, mood='scared', look=(0, -1), hands=(None, None))
STACK = [(GRN, in_doug), (PNK, in_gran), (SKY, in_twins), (LIM, in_goat), (RED_, in_yeti), (VIO, in_pals)]
TIES = ('E4574B', 'FFC23D', '4FA6E8', 'F4EFE6', '9A78E0', '3FB27F')
def campos(t):
    """How high the camera is: 0 at Doug's, 1 to 5 at the tents above him, then out of the snow."""
    K = [(RISE, 0.0)]
    for i, a in enumerate(TT): K += [(a - .06, i + 1.0 - .03), (a + .30, i + 1.03)]
    K += [(sun.t0 - .06, 6.28)]
    if t <= K[0][0]: return 0
    for (a, x), (b, y) in zip(K, K[1:]):
        if t <= b: return lerp(x, y, ease(ramp(t, a, b)))
    return K[-1][1]
def s_rise(c, t, u, d):
    """Shh. Shh. Shh. Shh. Shh."""
    v = campos(t); base = 1170; sc = lambda i: base + (v - i) * PITCH; top = sc(5) - DH - 300; dw = clamp((v - 4.2) / 1.5)
    if top > -200: dawn30(c, t, (250, top - 330), dw, 0, 0, top + 40)
    snowcut30(c, top, -60, H + 60, dawn=dw)
    X = 1006; yb = sc(-1); line(c, [(X, yb), (X, top - 700)], 24, INK); line(c, [(X, yb), (X, top - 700)], 12, rgb('C9D0EE'))
    for i in range(6): y = sc(i) - DH - 110; (line(c, [(X, y - 26), (X, y + 26)], 46, INK), line(c, [(X, y - 26), (X, y + 26)], 30, rgb(TIES[i])), [line(c, [(X - 14, y + q), (X + 14, y + q - 7)], 5, INK, .55) for q in (-14, 2, 18)]) if -100 < y < H + 100 else None      # every pole is tied to the one before
    if top > -60: snowcut30(c, top, top - 60, top + 1, dawn=dw, rim=True); pole30(c, X, top + 10, 560, t, 0, 1, 1, .9, .34)
    for i, (col, fn) in enumerate(STACK):
        y = sc(i)
        if not -80 < y < H + DH + 80: continue
        a = TT[i - 1] if i else 0; k = ease(ramp(t, a - .08, a + .08)) if i else 0; dome30(c, DX, y, DW, DH, col, t, press=.42, sag=.13 if i < 5 else .05, who=lambda c: (lamp30(c, 300 if i != 4 else -290, -330, 76, t + i, 1.0, 200), fn(c, t, k)))
        if i and t > a - .04: soundword(c, 'SHH!', DX + (160, -190, 170, -200, 0)[i - 1], y - DH + (150, 130, 140, 150, 130)[i - 1], 112, PAPER, t - a + .04, .72, 0, -26, (.10, -.10)[i % 2], .10)
    vignette(c, lerp(.34, .16, dw))
# ---------------- the morning ----------------
CREW = [('twin', 170, 900, 60), ('twin', 360, 886, 60), ('pal0', 744, 886, 60), ('pal1', 922, 900, 60), ('gran', 190, 1070, 68), ('yeti', 552, 1066, 86), ('goatman', 896, 1070, 68), ('doug', 236, 1264, 80), ('him', 556, 1268, 80), ('goat', 852, 1260, 74)]
NUM = {0: 1, 1: 2, 5: 3, 2: 4, 3: 5, 4: 6, 7: 7, 8: 8, 6: 9}      # nobody says anything about number three
ORDER = [5, 0, 3, 7, 2, 4, 1, 6, 8, 9]
def person30(c, kind, x, y, r, t, look=(0, 0), mug=True, **k):
    m = (.30, 1.42) if mug else None
    if kind == 'twin': twin30(c, x, y, r, t, look=look, mug=m if x < 200 else None)
    elif kind in ('pal0', 'pal1'): pal30(c, x, y, r, t, int(kind[3]), look=look, cards=False, mug=(-.25, 1.42) if mug and kind == 'pal1' else None)
    elif kind == 'gran': gran30(c, x, y, r, t, look=look, knit=False, mug=m)
    elif kind == 'yeti': yeti30(c, x, y, r, t, look=look, mug=(.55, 1.45) if mug else None)
    elif kind == 'goatman': goatman30(c, x, y, r, t, look=look)
    elif kind == 'doug': doug30(c, x, y, r, t, look=look, **k)
    elif kind == 'goat': goat30(c, x, y, r, t, look=look, scarf='4FA6E8')
    else: bust(c, x, y, r, t, halo=False, look=look, hands=(None, None), **k)
def crew30(c, t, ks, look=(0, 0), nums=None, pole=True):
    if pole: pole30(c, 556, 930, 560, t, 0, 1, 1, .9, .28)
    for i in sorted(range(10), key=lambda i: CREW[i][2]):
        kind, x, y, r = CREW[i]; k = ks[i]
        if k > .01: popup30(c, x, y, r, lambda c, X, Y, R_: person30(c, kind, X, Y, R_, t + i, look, **({'mood': 'calm'} if kind == 'him' else {})), k, i, 1.55 if kind != 'yeti' else 1.35)
        if nums and i in NUM: badge30(c, x + r * .98, y - r * (2.45 if kind != 'yeti' else 2.35), r * .40 + 12, NUM[i], out_back(nums[NUM[i] - 1], 2.2), EMBER)
def s_dawn(c, t, u, d):
    """One after the other, like toast."""
    SUNNY[0] = 1.0; a = on(sun, 2) - .10; ks = [out_back(ramp(u, a + .125 * ORDER.index(i), a + .125 * ORDER.index(i) + .22), 1.7) for i in range(10)]
    with Cam(c, lerp(1.06, 1.0, ease(u / d)), 540, 900): dawn30(c, t, (250, 560), 1, 0, 0, 800); snowfield30(c, t, 780); crew30(c, t, ks)
    vignette(c, .14)
def s_nine(c, t, u, d):
    """Count them."""
    SUNNY[0] = 1.0; q = on(sun, 5) - .06; N_ = [clamp((u - q - .062 * i) / .14) for i in range(9)]
    with Cam(c, lerp(1.03, 1.06, ease(u / d)), 546, 960): dawn30(c, t, (250, 560), 1, 0, 0, 800); snowfield30(c, t, 780); crew30(c, t, [1] * 10, (0, 0), N_)
    vignette(c, .14)
def s_goat(c, t, u, d):
    """It has read the book, too."""
    SUNNY[0] = 1.0
    with Cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 860): dawn30(c, t, (190, 520), 1, 0, 0, 860); snowfield30(c, t, 880); c.save(); c.translate(-90, 0); goat30(c, 640, 700, 200, t, look=(0, 0), chew=1.0, scarf='4FA6E8', blink=1 if .55 < u < .68 else 0); c.restore(); c.save(); c.translate(550 + 14 * math.sin(t * 11), 916); c.rotate(-.06 + .05 * math.sin(t * 11)); c.save(); poly(c, [(-260, 0), (-150, 34), (-80, 4), (0, 40), (70, 6), (150, 30), (260, 0), (300, 700), (-300, 700)]); c.clip(); book30(c, 0, 150, 340, (1, 1, 1, 1), 0, t); c.restore(); c.restore()
    vignette(c, .14)
def s_ribbon(c, t, u, d):
    """Oh."""
    SUNNY[0] = 1.0; q = on(why, 4) - .06; g = ease(ramp(u, on(why, 2), on(why, 2) + .25)); f = u > q + .62
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 600, 860):
        dawn30(c, t, (160, 560), 1, 0, 0, 820); snowfield30(c, t, 850); popup30(c, 930, 960, 52, lambda c, x, y, r: gran30(c, x, y, r, t, look=(-.6, -.6), knit=False), 1, 3); popup30(c, 470, 930, 60, lambda c, x, y, r: yeti30(c, x, y, r, t, look=(.9, -.5)), 1, 4, 1.35); pole30(c, 770, 1250, 860, t, 0, 1, 1, .9, .27); pt = (lerp(1.5, 1.95, g), lerp(1.3, -.55, g)); popup30(c, 290, 1262, 128, lambda c, x, y, r: doug30(c, x, y, r, t, look=(.9, -.3 * g), talk=talk_amt(why, t), point=pt), 1, 1, 1.75); popup30(c, 880, 1290, 100, lambda c, x, y, r: bust(c, x, y, r, t, halo=False, hands=(None, None), mood='calm' if not f else 'tired', look=(-.6, -1) if not f else (0, 0), blink=1 if q + .74 < u < q + .86 else 0), 1, 2, 1.7)
    vignette(c, .14)
def s_far(c, t, u, d):
    """Eight more of them, and it is only seven in the morning."""
    SUNNY[0] = 1.0; q = on(far, 2) - .10; k = ease(clamp(u / d)); turn = ease(ramp(u, here(far.t1) + .16, here(far.t1) + .34)); bl = here(far.t1) + .56
    with Cam(c, lerp(1.0, 1.05, k), 520, 860):
        dawn30(c, t, (620, 540), 1, 0, 0, 760); snowfield30(c, t, 800, slope=-.10, seed=5); N = 8; w = ease(ramp(u, .0, .25))
        for i in range(N): v = i / (N - 1); x = lerp(-110, 540, v ** 1.15) + 60 * u; y = 860 - .10 * (x - 540) + 26 * v + 40 * v * v; hiker30(c, x, y, lerp(120, 330, v ** 1.5), N - 1 - i, t, 1, 1, w if i == N - 1 else (w if i % 3 == 1 else 0))
        pole30(c, 916, 1264, 820, t, 0, 1, 1, .5, .235, tails=.42); popup30(c, 500, 1310, 112, lambda c, x, y, r: (from_behind(c, x, y, r, t, lit=1, pack=False) if turn < .5 else bust(c, x, y, r, t, halo=False, hands=(None, None), mood='tired', look=(0, 0), blink=1 if bl < u < bl + .12 else 0)), 1, 2, 1.7)
    vignette(c, .14)

SHOTS = [(0, s_storm), (hook.at(10) - .09, s_sleep), (under.t0 - .06, s_under), (title.t0 - .10, s_title), (air.t0 - .05, s_vent), (air.at(5) - .10, s_noair), (air.at(10) - .08, s_stove), (air.at(15) - .10, s_co), (dig.t0 - .05, s_out), (dig.at(4) - .06, s_dig), (mark.t0 - .05, s_mark), (mark.at(9) - .08, s_spot), (book.t0 - .05, s_crawl), (book.at(5) - .16, s_book),
         (two.t0 - .05, s_two), (two.at(3) - .08, s_push), (two.t1 + .10, s_back), (toes.t0 - .05, s_roll), (toes.at(4) - .12, s_snore), (toes.at(7) - .10, s_toes), (up.t0 - .05, s_solid), (up.at(5) - .06, s_shaft), (up.at(15) - .10, s_zip), (up.t1 + .74, s_doug), (doug.at(3) - .04, s_onroof), (RISE, s_rise), (sun.t0 - .06, s_dawn), (sun.at(5) - .10, s_nine), (sun.at(7) - .08, s_goat), (why.t0 - .10, s_ribbon), (far.t0 - .20, s_far)]
START = {f.__name__: a for a, f in SHOTS}; STARTS = [a for a, _ in SHOTS] + [TOTAL]
DAY = {'s_dawn', 's_nine', 's_goat', 's_ribbon', 's_far'}; NOCLOCK = {'s_title'}
def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; SUNNY[0] = 0.0
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm in DAY else 0)
    draw_caption(c, CH, t, CAP_Y)
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep30_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
