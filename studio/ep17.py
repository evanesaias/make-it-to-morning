"""Episode 17: the sign. A train has hit his car, it is 7:26 in the morning, and a deputy who writes everything down wants to know why. Every answer goes a few minutes further back: the crash, the mile it needed, the way he ran,
the call, the pizza he left behind. So the last picture is the first thing that happened. He stopped on the tracks to read a sign.
What gives it away: the first order is "Do not tell her why", he likes every question but one, and from 12:34 on there is a lot of reading going on. The clock runs backwards all the way to 12:31, and then the horn that ends the film is the train that begins it."""
import sys
from assets_rail import *
from assets_moose import from_behind
from assets_cave import soundword
from assets_desert import timer3

PLAN = [('hook', .44, .26), ('made', .10, .40), ('d1', .10, .16), ('a1', .05, .42), ('d2', .05, .12), ('a2', .05, .34), ('d3', .05, .16), ('a3', .05, .22), ('d4', .05, 1.60), ('a4', 0, .36), ('d5', .05, .14), ('a5', .05, .36), ('d6', .05, .14), ('a6', .05, .46), ('d7', .05, .12), ('a7', .05, .34), ('d8', .05, .45), ('d9', .05, .16), ('a9', .05, .34), ('d10', .05, .22), ('a10', .05, 1.38), ('d11', .05, .42), ('a11', .05, .34), ('d12', .05, .50), ('end', .05, 2.62)]
L, TOTAL = timeline('ep17', PLAN)
CH = caption_chunks(L); SAY['deputy'] = rgb('8FE6FF')
hook, made, d1, a1, d2, a2, d3, a3, d4, a4, d5, a5, d6, a6, d7, a7, d8, d9, a9, d10, a10, d11, a11, d12, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and ch['t0'] > hook.at(6) - .10: ch['col'] = EMBER
CH = [ch for ch in CH if not (ch['key'] == 'made' and ch['t0'] < made.at(5) - .10)]      # those words are the title
HIT = .30                                      # the first thing one sees
BANG = a4.at(10) + .02                         # and the same moment from the side
FALL = a10.t1 + .18; LAND = FALL + .42         # the oak has had enough
LAST = end.t1                                  # after the last word
DIE, FFWD = LAST + 1.32, LAST + 1.72                 # the car dies; and ten minutes in a second
M0, M1 = 31, 446      # 12:31 AM; 7:26 AM, sunrise in Galesburg, Illinois, on Dec 31
def dawn17(c, t, dx=-210, sx=250, tree=540, th=640, tb=1012, train=True, car_=True, sun=84):
    """Sunrise over the scene of the accident: the train still stands there, and so does the oak."""
    field17(c, 'dawn', t, dx, sun=(sx, 700, sun, 1))
    if train: c.rectangle(-300, 846, W + 600, 12); fillc(c, '7A4A5E'); side17(c, 1010, 848, 300, t, v=0, n=9, lit=.95, beam=0)
    if tree is not None:
        soft(c, tree, tb + 6, 210, 26, (.25, .10, .25), .45); oak17(c, tree, tb, th); k = th / 640; bear17(c, tree + 236 * k, tb - 470 * k, 62 * k, .95, True); c.save(); c.translate(tree - 212 * k, tb - 372 * k); c.rotate(.12 * math.sin(t * 1.9)); piece17(c, 'pack', 0, 40 * k, 80 * k); c.restore()
        if car_: fallen17(c, t, tree, th, tb)
def fallen17(c, t, x, th, tb):
    k = th / 640
    if t < FALL: j = .02 * math.sin(t * 2.3) + (.05 * math.sin(t * 60) if t > FALL - .20 else 0); wreck17(c, x + 6, tb - 437 * k, 330 * k, -.33 + j, t); return
    v = ramp(t, FALL, LAND); y = lerp(tb - 437 * k, tb - 34 * k, v * v); q = t - LAND; b = 22 * k * math.exp(-q * 7) * abs(math.sin(q * 17)) if q > 0 else 0; dust17(c, x + 40 * k, tb - 14 * k, q, 1.35 * k, 'FFE2B4', 4, 20); wreck17(c, x + 6 + 40 * k * v, y - b, 330 * k, lerp(-.33, .10, v) + (.10 * math.exp(-q * 6) * math.sin(q * 26) if q > 0 else 0), t, blink_=1 if q < .5 else 0); dust17(c, x + 40 * k, tb + 34 * k, q, .62 * k, 'FFE9C8', 9, 9)
def him17(c, x, y, r, t, cup=None, arm=None, bend=1, tilt=0.0, side=1, **f):
    """Him in a foil blanket. arm: one hand that comes out of it, from the head in r; cup: the hand with the coffee."""
    f.setdefault('halo', False); bust(c, x, y, r, t, hands=(None, None), tilt=tilt, **f); foil17(c, x, y, r, t)
    if cup: hx, hy = x + cup[0] * r, y + cup[1] * r; cup17(c, hx, hy + r * .22, r * .92, t); c.new_path(); c.arc(hx + r * .30 * side, hy - r * .14, r * .25, 0, 2 * math.pi); fill_stroke(c, EMBER, r * .10)
    rr(c, x - r * .62, y + r * .86, r * 1.24, r * .42, r * .2); fill_stroke(c, mix(TEAL, INK, .22), r * .10); head(c, x, y, r, tilt=tilt, **f)
    if arm: sleeve(c, (x + side * r * .95, y + r * 1.75), (x + arm[0] * r, y + arm[1] * r), r, bend)
def doris(c, t, x, y, r, o=None, pad_=True, write=0.0, hands=None, pen=None, **f):
    """Doris with her notebook. o: the line she is saying."""
    tk = talk_amt(o, t) if o and o.t0 <= t < o.t1 else 0; w = 9 * write * math.sin(t * 31); h = hands or ((-.62, 2.80), (.55 + w / r, 2.42 + .3 * w / r)); f.setdefault('talk', tk); deputy17(c, x, y, r, t, h, pad_=(x - .30 * r, y + 2.72 * r, -.05) if pad_ else None, pencil=False, **f)
    if pen is None and h[1]: pencil17(c, x + h[1][0] * r - .42 * r, y + h[1][1] * r + .26 * r, r * 1.15, -.50 + .04 * math.sin(t * 31) * write)
def nightcar(c, x=540, y=1300, s=520, **k): k.setdefault('lights', 1.0); car(c, x, y, s, cover=0, beam=k.pop('beam', False), t=0, **k)

# ---------------- 12:41, and 7:26 ----------------
def s_hit(c, t, u, d):
    """Bang."""
    q = u - HIT; s = lerp(560, 960, ramp(u, 0, HIT) ** 1.5) if q < 0 else 960 + 34 * out_cubic(q / 1.2); sm = q * .62
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 1000, shake(t, HIT, 20, 4, 37), shake(t, HIT, 34, 5, 43)):
        track17(c, t, 'night', 1.0, signs=u < HIT + .02); loco17(c, 540, 1300, s, t, face=.2 + .8 * ramp(u, .08, HIT), sway=1)
        if q < 0: nightcar(c, driver=None)
        else: burst17(c, 540, 1300, 520, sm); flash17(c, 540, 1130, 520, q)
        j, w = ramp(u, 0, .62), u * 26 + .6
        if j < 1: hero(c, lerp(884, 1190, j ** 1.15), lerp(1238, 1050, j), lerp(300, 236, j), feet=((.20 * math.sin(w) - .04, -.13 * max(0, math.cos(w))), (-.20 * math.sin(w) - .04, -.13 * max(0, -math.cos(w)))), hands=((.20 * math.cos(w), -.02), (.22, -.14)), lean=.34, pack=False, mood='shock', look=(-1, .1))      # up and to the right: towards the train, away from the tracks
    wash(c, (1, 1, .94), .85 * math.exp(-((u - HIT - .02) / .06) ** 2)); vignette(c, .40)
def s_her(c, t, u, d):
    """She clicks her pencil."""
    a = ease(ramp(u, .10, .36)); b = ease(ramp(u, .46, .74)); h = (lerp(lerp(1.0, .62, a), .55, b), lerp(lerp(2.6, -1.30, a), 2.42, b)); got = u > .42
    with Cam(c, 1.0 + .07 * ease(u / d), 540, 760):
        dawn17(c, t, dx=-90, sx=905, tree=None, train=False); x, y, r = 540, 770, 200; deputy17(c, x, y, r, t, ((-.62, 2.80), h), bends=(1, -1), pad_=(x - .30 * r, y + 2.72 * r, -.05), pencil=not got, look=(0, .1), over=1, brow=ease(ramp(u, .75, .95)), lids=.44)
        if got: pencil17(c, x + (h[0] - .42) * r, y + (h[1] + .26) * r, r * 1.15, -.50)
    vignette(c, .34)
def s_made(c, t, u, d):
    with Cam(c, 1.08 - .07 * ease(u / d), 540, 1000): dawn17(c, t, sx=540, tree=None, train=True); him17(c, 540, 985, 176, t, cup=(1.02, 2.0), mood='happy', tilt=.05 * math.sin(t * 5))
    with Cam(c, .97, CX, 560): title17(c, u, 560)
    vignette(c, .30)
def s_explain(c, t, u, d):
    """Oh. Right. That."""
    a = made.at(7); lk = ease(ramp(t, a, a + .2)); bk = ease(ramp(t, a + .45, a + .62)); hq = u - .30; hy = lerp(620, 1000, clamp(hq / .5) ** 2) if hq < .5 else 1000 - 40 * abs(math.sin((hq - .5) * 9)) * math.exp(-(hq - .5) * 3)
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 820): dawn17(c, t, sx=150); (tire17(c, 640 + 120 * max(0, hq), hy, 26, hq * 8) if hq > 0 else None); him17(c, 212, 800, 128, t, cup=(.78, 2.15), mood='happy' if lk < .5 else 'scared', look=(lerp(0, 1.1, lk), lerp(0, -.8, lk) * (1 - bk))); doris(c, t, 872, 792, 126, lids=.44, look=(-1.0, .1), brow=bk)
    vignette(c, .32)

# ---------------- why, why, why ----------------
def s_sir(c, t, u, d):
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 780): dawn17(c, t, dx=-120, sx=930, tree=None, train=False); doris(c, t, 540, 780, 196, d1, look=(-.7, 0), lids=.46)
    vignette(c, .34)
def s_tree(c, t, u, d):
    """The two of them, looking at it."""
    sl = u - .55
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 560, 640): dawn17(c, t, sx=170, tree=560, th=960, tb=1160); (slice17(c, 720 - 10 * math.sin(sl * 9), lerp(660, 1120, clamp(sl / .9) ** 2), 74, sl * 3) if sl > 0 else None)
    from_behind(c, 262, 1262, 118, t, 'him', 1.0, tilt=.06, pack=False); foil_back(c, 262, 1262, 118, t); deputy_back17(c, 815, 1250, 118, -.05); vignette(c, .32)
def foil_back(c, x, y, r, t):
    c.save(); c.rectangle(-60, y + r * .92, W + 120, 1200); c.clip(); foil17(c, x, y, r, t); c.restore(); path(c, ('M', x - r * .78, y + r * 1.12), ('C', x - r * .4, y + r * .72, x + r * .4, y + r * .72, x + r * .78, y + r * 1.12), ('C', x + r * .4, y + r * 1.46, x - r * .4, y + r * 1.46, x - r * .78, y + r * 1.12), 'Z'); fill_stroke(c, rgb('F0C65A'), r * .10)
def s_undo(c, t, u, d):
    """The same second, the other way round."""
    v = 1 - ramp(u, .06, .74); s = lerp(960, 120, ease(ramp(u, .42, 1.18))); far = ramp(u, 1.0, 1.25)
    with Cam(c, 1.04 - .04 * ease(u / d), 540, 1000, 0, 8 * v * math.sin(t * 70)):
        track17(c, t, 'night', lerp(1.0, .5, far)); loco17(c, 540, lerp(1300, 800, ease(ramp(u, .42, 1.18))), s, t, face=1 - ramp(u, .3, .6)) if s > 150 else dots17(c, 540, 786, 60 * (1 - .4 * far)); burst17(c, 540, 1300, 520, v ** 1.4 * 1.25) if v > .02 else nightcar(c); flash17(c, 540, 1130, 420, .30 - (u - .52)) if .52 < u < .82 else None
        for i in range(7): yy = (i * 311 + t * 2600) % 2000 - 60; line(c, [(-20, yy), (W + 20, yy)], 4 + 3 * (i % 3), (1, 1, 1), .16 * v)
    tape17(c, 176, 384, 92, -1, ramp(u, 0, .08) * (1 - ramp(u, 1.05, 1.25)) * (.55 + .45 * (math.sin(t * 16) > -.3)))
    vignette(c, .42)
def s_d2(c, t, u, d):
    """She writes it down."""
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 780): dawn17(c, t, dx=-300, sx=150, tree=None, train=True); doris(c, t, 560, 790, 186, d2, write=1 if u < .55 else 0, look=(-.4, .9) if u < .55 else (-.8, 0), lids=.60 if u < .55 else .44)
    vignette(c, .34)
def s_brake(c, t, u, d):
    """It really tried."""
    with Cam(c, 1.04 + .06 * ease(u / d), 540, 900, 7 * noise(t * 13), 7 * noise(t * 11, 2)): field17(c, 'night', t); brake17(c, 470, 1230, 380, t, .95, 1.0); soundword(c, 'SCREEE', 560, 420, 176, rgb('FFE08A'), u, 2.0, 0, -20, -.06, .15)
    vignette(c, .45)
def s_mile(c, t, u, d):
    """One mile of it."""
    k = ramp(u, 0, d - .22); x = 4300 * (1 - (1 - k) ** 2.1); v = (1 - k) ** 1.1
    with Cam(c, 1.0, 540, 900, 5 * v * noise(t * 13), 4 * v * noise(t * 11, 2)):
        field17(c, 'night', t, -210 - .06 * x); [line(c, [(X - w * v, y), (X + 20, y)], h, (1, 1, 1), .13 * v) for i in range(14) for X, y, w, h in [((i * 397 - x * (1.0 + .05 * i)) % 1500 - 200, 900 + 66 * (i % 11), 330, 3 + i % 3)]]
        c.rectangle(-60, 1232, W + 120, 800); fillc(c, '1F4F45'); fx = lambda X, y: 540 + (X - 540) * lerp(1.0, 1.75, (y - 1232) / 720)
        for i in range(32):      # the first of the eighteen
            X = 215 * i - x * 1.12 + 330
            if -260 < X < W + 260: g = i % 10; poly(c, [(fx(X - 5, 1232), 1232), (fx(X + 5, 1232), 1232), (fx(X + 5, 1960), 1960), (fx(X - 5, 1960), 1960)]); fillc(c, 'E8F4E4', .55); text(c, ('G', '10', '20', '30', '40', '50', '40', '30', '20', '10')[g], fx(X, 1610), 1650, 118, rgb('E8F4E4'), a=.62) if False else (c.save(), c.translate(fx(X, 1600), 1650), text(c, ('GOAL', '10', '20', '30', '40', '50', '40', '30', '20', '10')[g], 0, 0, 120 if g else 84, mix(rgb('1F4F45'), rgb('E8F4E4'), .66)), c.restore())
        line(c, [(-40, 1240), (W + 40, 1240)], 12, 'E8F4E4', .55) if False else (c.rectangle(-60, 1236, W + 120, 10), fillc(c, 'E8F4E4', .55))
        c.rectangle(-60, 1150, W + 120, 80); fillc(c, '2A3358'); [rrect_(c, (i * 96 - x) % 1344 - 120, 1146, 54, 26, 5, rgb('3A3450'), 6) for i in range(14)]; line(c, [(-40, 1140), (W + 40, 1140)], 18, INK); line(c, [(-40, 1138), (W + 40, 1138)], 9, rgb('AEB8DA'))
        for i, lab in enumerate(('1/4', '1/2', '3/4', '1 MILE')): X = 870 + (i + 1) * 1075 - x; milepost17(c, X, 1136, 420 if i == 3 else 330, lab, 1.0, i == 3) if -200 < X < W + 200 else None
        side17(c, 812, 1130, 900, t, v=1, n=2, sparks=.35 + .65 * v); soundword(c, 'SCREEE', 300, 520, 130, rgb('FFE08A'), u, 2.4, 0, -10, -.05, .2, a=.55 + .45 * v)
    vignette(c, .42)
def s_18(c, t, u, d):
    """Count them."""
    k = ramp(u, .02, a2.at(13) - START['s_18'] + .15); pn = out_back((t - a2.at(12)) / .22, 1.8)
    c.set_source_rgb(*rgb('10204A')); c.paint(); soft(c, 540, 700, 800, 800, rgb('2F6B4A'), .5); c.rectangle(52, -20, 118, H + 40); fillc(c, '3C4668'); [rrect_(c, 58, -40 + 62 * i, 106, 26, 5, rgb('4A3A48'), 6) for i in range(33)]; [line(c, [(x, -20), (x, H + 20)], w, col) for x in (82, 140) for w, col in ((15, INK), (8, rgb('AEB8DA')))]
    c.rectangle(-60, 1560, W + 120, 190); fillc(c, '2B3566'); [line(c, [(-60, y), (W + 60, y)], 9, rgb('E8ECFF'), .45) for y in (1572, 1738)]; [line(c, [(230 + 180 * i, 1655), (320 + 180 * i, 1655)], 10, rgb('FFC23D'), .75) for i in range(5)]; [line(c, [(x, 1540), (x, 1770)], w, col) for x in (82, 140) for w, col in ((15, INK), (8, rgb('AEB8DA')))]; topcar17(c, 111, 1655, 250); topman(c, 560, 1655, 104, math.pi, t); top17(c, 111, lerp(330, 1180, ease(clamp(u / (d - .2)))), 92, 3)
    with Cam(c, 1.0 + .04 * ease(u / d), 600, 760): n = tile18(c, k, t)
    vignette(c, .35)
def s_d3(c, t, u, d):
    """Good point."""
    a = d3.at(3); up = 1 - ease(ramp(t, a, a + .25))
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 820): dawn17(c, t, sx=150); him17(c, 212, 800, 128, t, cup=(.78, 2.15), mood='calm', look=(1, -.8 * up)); doris(c, t, 872, 792, 126, d3, look=(-1.0, lerp(.1, -1.0, up)), lids=.44 - .2 * up)
    vignette(c, .32)
def s_ran(c, t, u, d):
    """Very fast."""
    w = u * 21; b = 24 * abs(math.sin(w)); glare_ = .8 + .2 * math.sin(t * 40)
    with Cam(c, 1.0 + .22 * ease(u / d), 540, 860, 8 * math.sin(w * .5), 0):
        field17(c, 'night', t); glow(c, 80, 700, 900, rgb('FFF0C0'), .55 * glare_)
        for i in range(18): a = i * .349 + .1; r0 = 520 + 90 * math.sin(i * 2.7 + t * 30); line(c, [(540 + math.cos(a) * r0, 860 + math.sin(a) * r0 * 1.3), (540 + math.cos(a) * (r0 + 380), 860 + math.sin(a) * (r0 + 380) * 1.3)], 8, (1, 1, 1), .26)
        bust(c, 540, 800 - b, 180, t, hands=((-1.35, 1.7 + 1.0 * math.sin(w)), (1.35, 1.7 - 1.0 * math.sin(w))), bends=(1, -1), pack=False, mood='shock', look=(.5 * math.sin(t * 7), 0), tilt=.07 * math.sin(w), halo=False)
    vignette(c, .45)
def s_which(c, t, u, d):
    """She has drawn it for him. After the answer the same page stays in the picture."""
    ka, kb = ease(ramp(t, d4.at(1) + .02, d4.at(1) + .24)), ease(ramp(t, d4.at(1) + .30, d4.at(1) + .52)); ans = t - a4.t0 if t >= a4.t0 else None; tm = (t - d4.t1) / (a4.t0 - d4.t1)
    with Cam(c, 1.0 + .05 * ease(u / d), 560, 760):
        dawn17(c, t, sx=930, tree=None, train=False); wash(c, (.10, .05, .16), .28); arm17(c, (-120, 1900), (150, 1190), 300, 1); arm17(c, (1200, 1900), (950, 1190), 300, -1); (x0, y0), (x1, y1) = sketch17(c, t, ka, kb, ans)
        if ans is None and 0 <= tm < 1: timer3(c, 422, 1130, tm, 80)
        if ans is not None: k = ease(ramp(ans, .30, 1.70)); topman(c, lerp(x0, x1, k), lerp(y0, y1, k), 86, -math.pi / 4, t)      # the little man goes where he should
    vignette(c, .30)
def topman(c, x, y, s, rot, t):
    from assets_ice import topdown; topdown(c, x, y, s, rot, t, .8, 1.0)
def aside(c, t, dx=-210, pan=0):
    """Across the track, from his side of it. pan: how far we have gone along it."""
    field17(c, 'night', t, dx - .25 * pan); c.rectangle(-300, 1010, W + 600, 66); fillc(c, '2A3358'); [rrect_(c, i * 78 - 60 - pan % 78, 1010, 44, 22, 4, rgb('3A3450'), 5) for i in range(18)]; line(c, [(-40, 1004), (W + 40, 1004)], 15, INK); line(c, [(-40, 1002), (W + 40, 1002)], 7, rgb('AEB8DA'))
def s_fly(c, t, u, d):
    """Physics. Slowly, so that one can see it."""
    q = t - BANG; go = a4.at(15) + .02; w_ = (q * .90 if q < .33 else .297 + (q - .33) * .07) if t < go else .297 + (go - BANG - .33) * .07 + (t - go) * .50; nose = lerp(-520, 440, ramp(t, BANG - .85, BANG)) if q < 0 else 440 + 40 * out_cubic(q / .3) + 24 * max(0, min(t, go) - BANG) + 230 * out_cubic((t - go) / 1.0)
    with Cam(c, 1.0 + .04 * ease(u / d), 600, 900, 0, shake(t, BANG, 26, 5, 40)):
        pan = 400 * ease(ramp(t, go + .04, go + .95)); aside(c, t, -210, pan); c.save(); c.translate(-pan, 0); poly(c, [(440, 996), (600, 996), (860, 1960), (380, 1960)]); fillc(c, '2A3252'); back17(c, 520, 1016, 210, .95) if q < 0 else None; side17(c, nose, 1000, 760, t, v=1, n=5, sparks=.8); (spray17(c, 520, 1080, 500, w_, wide=1.12), flash17(c, 540, 900, 260, q)) if q >= 0 else None
        k = ease(ramp(u, 0, .95)); w = u * 19; run = 1 - ramp(u, .88, 1.08); hero(c, lerp(395, 112, k), lerp(1120, 1560, k), lerp(290, 400, k), feet=((.16 * math.sin(w) * run - .06, -.10 * max(0, math.cos(w)) * run), (-.16 * math.sin(w) * run + .06, -.10 * max(0, -math.cos(w)) * run)), hands=((-.17, -.16), (.17, -.16)) if run < .5 else ((-.15 * math.sin(w), .08), (.15 * math.sin(w), .08)), lean=-.20 * run, crouch=.5 * (1 - run), facing=-1 if run > .5 else 1, pack=False, mood='scared' if q < 0 else 'shock', look=(-1, 0) if q < 0 else (1, -.2))
        if t > go: [line(c, [(560 + 90 * i + 420 * (t - go), y), (760 + 90 * i + 520 * (t - go), y)], 11, (1, 1, 1), .45 * ramp(t, go, go + .15) * (1 - ramp(t, go + .6, go + 1.0))) for i, y in enumerate((610, 700, 800))]
        c.restore()
    vignette(c, .42)
def s_other(c, t, u, d):
    """Not that way."""
    a = a4.at(24) - .04; q = t - a; w = u * 20; x = lerp(300, 610, ramp(u, 0, a - START['s_other'])) + (40 * out_cubic(q / .4) if q > 0 else 0); n = a4.at(27); run = 1 if q < 0 else 0
    with Cam(c, 1.0 + .05 * ease(u / d), 560, 960, 0, shake(t, a, 16)):
        aside(c, t, -330); side17(c, 210 + 60 * u, 1000, 760, t, v=1, n=3, sparks=.5)
        for i, (kind, sz, sp, h, ph) in enumerate((('door', 150, 1.15, 260, .5), ('wheel', 96, 1.3, 330, 1.7), ('plate', 84, 1.45, 190, 2.4), ('slice', 90, 1.6, 300, 3.1), ('box', 120, 1.0, 220, 4.0))): v = (u * .62 * sp + ph * .21) % 1; piece17(c, kind, lerp(60, 1240, v), 1130 - h * math.sin(math.pi * v) * 1.7, sz, v * 9 + ph)
        c.push_group(); hero(c, x, 1262 - (60 * math.sin(math.pi * clamp(q / .5)) if q > 0 else 0), 400, pack=False, feet=((.17 * math.sin(w), -.12 * max(0, math.cos(w))), (-.17 * math.sin(w), -.12 * max(0, -math.cos(w)))) if run else ((-.12, -.10), (.20, -.14)), hands=((-.16 * math.sin(w), .08), (.16 * math.sin(w), .08)) if run else ((-.24, -.14), (.26, -.10)), lean=.20 if run else .55, mood='scared' if run else 'shock', look=(-1, 0)); c.pop_group_to_source(); c.paint_with_alpha(.92)
        if q < 0: tire17(c, lerp(-60, x - 74, ramp(t, a - .75, a)), 1186 - 120 * abs(math.sin((t - a) * 8.4)), 62, t * 13)
        else: tire17(c, x - 74 - 260 * q, 1100 - 420 * q + 1300 * q * q, 62, t * 9); slice17(c, x + 100, 1262 - 262, 96, .9)
        cross_(c, x + 268, 800, 88, t - n + .10)
    vignette(c, .42)

# ---------------- 12:34 ----------------
def s_d5(c, t, u, d):
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 780): dawn17(c, t, dx=-150, sx=930, tree=None, train=False); doris(c, t, 540, 790, 190, d5, look=(-.6, 0), brow=ease(ramp(u, .7, .9)), over=.6, lids=.44)
    vignette(c, .34)
def s_sign(c, t, u, d):
    """That one is a good sign to read."""
    k = ease(ramp(t, a5.at(9) - .1, a5.at(12) + .1)); p = out_back(ramp(t, a5.at(4) - .1, a5.at(4) + .15), 1.4); tk = .8 * abs(math.sin(t * 13)) if t > a5.at(9) else 0
    with Cam(c, lerp(1.0, 1.16, k), 420, 640):
        field17(c, 'night', t, -60); line(c, [(400, 1960), (400, 500)], 40, INK); line(c, [(400, 1960), (400, 500)], 22, rgb('8E97B8')); soft(c, 420, 700, 620, 520, rgb('9CC8FF'), .22); ens17(c, 420, 690, 700 * lerp(.96, 1.0, p), lerp(.72, 1.0, p)); bust(c, 830, 1010, 132, t, hands=((-1.05, 3.3), (1.02, .42)), bends=(1, 1), pack=False, mood='calm', look=(-1, -.7), talk=tk, halo=False); c.save(); c.translate(830 + 1.02 * 132, 1010 + .16 * 132); c.rotate(.12); rrect_(c, -24, -66, 48, 132, 12, rgb('2B2F5C'), 9); c.restore(); c.new_path(); c.arc(830 + 1.10 * 132, 1010 + .42 * 132, 36, 0, 2 * math.pi); fill_stroke(c, EMBER, 12)
    vignette(c, .42)
def s_board(c, t, u, d):
    """Somebody has a red button for this."""
    a = a5.at(17) - .1; v = ease(ramp(t, a - .35, a - .05)); b = 1 if a - .05 < t < a + .14 else 0
    with Cam(c, 1.0 + .04 * ease(u / d), 540, 760):
        board17(c, t, a + .05, .75, ramp(u, 0, d), .84); c.rectangle(-60, 1196, W + 120, 900); fillc(c, '18225A'); line(c, [(-60, 1196), (W + 60, 1196)], 16, INK); c.save(); c.translate(540, 1150); rrect_(c, -190, -34, 380, 110, 28, rgb('4A5274'), 16); path(c, ('M', -118, -34), ('L', -118, -62 + 22 * b), ('C', -118, -112 + 22 * b, 118, -112 + 22 * b, 118, -62 + 22 * b), ('L', 118, -34), 'Z'); fill_stroke(c, rgb('E8384F'), 15); text(c, 'STOP', 0, 44, 62, PAPER, track=4); c.restore()
        sleeve(c, (1290, 1420), (lerp(980, 575, v), lerp(1000, 1046 + 22 * b, v)), 230, 1, rgb('4B8FE0'), rgb('C98A62'))
    vignette(c, .42)
def s_d6(c, t, u, d):
    """Next page."""
    f = ramp(u, .02, .30)
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 780): dawn17(c, t, dx=-260, sx=120, tree=None, train=True); doris(c, t, 540, 790, 190, d6, look=(-.5, .2), lids=.48); (c.save(), c.translate(540 - .30 * 190, 790 + 2.72 * 190 - 116), c.scale(1, math.cos(f * math.pi)), rrect_(c, -88, 0, 176, 210, 10, rgb('FFFBEF'), 9), c.restore()) if 0 < f < 1 else None
    vignette(c, .34)

# ---------------- 12:32 ----------------
def s_out(c, t, u, d):
    """Out."""
    k = ease(ramp(u, .06, .62)); w = u * 22
    with Cam(c, 1.0 + .05 * ease(u / d), 600, 1050): track17(c, t, 'night', 0); nightcar(c, 470, 1300, 560, cabin=.7); (c.save(), c.translate(496, 1130), c.scale(lerp(.2, 1, ease(ramp(u, 0, .2))), 1), piece17(c, 'door', 60, 40, 170, 0, .95), c.restore()); hero(c, lerp(560, 900, k), 1306 - 70 * math.sin(math.pi * k), 350, feet=((.16 * math.sin(w), -.10 * max(0, math.cos(w))), (-.16 * math.sin(w), -.10 * max(0, -math.cos(w)))), hands=((-.18, .02), (.24, -.04)), lean=.22, mood='scared', look=(1, 0), pack=False); [line(c, [(lerp(560, 900, k) - 120 - 60 * i, 1090 + 60 * i), (lerp(560, 900, k) - 210 - 60 * i, 1090 + 60 * i)], 10, (1, 1, 1), .4 * (1 - k)) for i in range(3)]
    vignette(c, .45)
def s_sight(c, t, u, d):
    """Nothing. Nothing at all."""
    a = a6.at(6); k = ease(ramp(t, a + .35, a + .60)); lk = math.sin(u * 3.4)
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 800): track17(c, t, 'night', 0); nightcar(c, 400, 1300, 470, lights=.9); hero(c, 880, 1330, 470, hands=((-.18, .20), (.13, -.25)) if k < .5 else ((-.15, .19), (.15, .19)), mood='calm', look=(-1.0, -.5) if k < .5 else (0, .1), facing=-1, pack=False, blink=1 if .55 < k < .62 else 0); [(c.new_path(), c.arc(486 + 54 * i, 690, 12, 0, 2 * math.pi), fillc(c, PAPER, .85 * ramp(u, .45 + .2 * i, .55 + .2 * i))) for i in range(3)]
    vignette(c, .48)
def s_left(c, t, u, d):
    """Goodbye, everything."""
    k = ease(ramp(u, 0, d)); wv = ease(ramp(t, a6.at(12) - .1, a6.at(12) + .2)); x0, y0, f = 20, 1310, .72; win = lambda P: (c.save(), poly(c, [(x0 + v * f, y0 + w * f) for v, w in P]), c.clip())
    with Cam(c, 1.03 + .06 * k, 400, 1080):
        track17(c, t, 'night', 0); nightcar(c, 380, 1310, 720, lights=.9, cabin=1.0)
        win(((380, -322), (380, -434), (516, -436), (566, -424), (632, -322))); c.translate(x0 + 498 * f, y0 - 356 * f); c.scale(.80, 1); piece17(c, 'box', 0, 0, 86, -.05); c.restore()
        win(((138, -322), (166, -424), (350, -434), (350, -322))); piece17(c, 'pack', x0 + 292 * f, y0 - 340 * f, 92, .06); bear17(c, x0 + 214 * f, y0 - 352 * f, 84); c.restore()
    from_behind(c, 848, 1130, 132, t, 'him', .92, tilt=-.10 * k, hands=((lerp(-1.1, -1.75, wv) + .16 * wv * math.sin(t * 15), lerp(3.2, -.35, wv)), None), bends=(1, -1), pack=False); vignette(c, .46)
def s_pizza(c, t, u, d):
    """It still had its seat belt on."""
    k = ease(ramp(u, .10, .5))
    with Cam(c, 1.0 + .10 * ease(u / d), 540, 960): seat17(c, t, 1, k); [(c.new_path(), c.arc(540 + 330 * math.sin(i * 2.4), 1150 - ((t * 70 + i * 83) % 640), 5 + i % 3 * 2, 0, 2 * math.pi), fillc(c, 'FFF6D0', .8 * k)) for i in range(16)]
    vignette(c, .5)

# ---------------- a moment for the pizza ----------------
def s_d7(c, t, u, d):
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 780): dawn17(c, t, dx=-150, sx=930, tree=None, train=False); doris(c, t, 540, 790, 206, d7, look=(-.8, .05), over=1, brow=ease(ramp(u, .02, .18)), lids=.34)
    vignette(c, .34)
def s_a7(c, t, u, d):
    """Pepperoni."""
    q = u - .28; land = .52; y = lerp(300, 632, clamp(q / (land - .28 + .10)) ** 2) if q < .34 else 632; tear = ramp(u, .15, 1.0)
    with Cam(c, 1.0 + .08 * ease(u / d), 500, 800): dawn17(c, t, dx=-60, sx=150, tree=None, train=True); him17(c, 500, 800, 178, t, cup=(1.05, 2.15), mood='sad', look=(.2, .7), blink=1 if .62 < u < .72 else 0); (slice17(c, 620, y, 120, lerp(2.4, 1.35, clamp(q / .34))) if q > 0 else None); ty = lerp(845, 960, tear); oval(c, 402, ty, 12, 17); fillc(c, 'BFE4FF', .95 * (tear > 0))
    vignette(c, .32)
def s_d8(c, t, u, d):
    """She means it."""
    k = ease(ramp(u, .05, .40)); n = .05 * math.sin(math.pi * ramp(t, d8.at(4), d8.t1 + .1))
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 780): dawn17(c, t, dx=-150, sx=930, tree=None, train=False); doris(c, t, 540, 790 + 60 * n * 4, 196, d8, hands=((-.62, 2.80), (lerp(.55, .36, k), lerp(2.42, 2.06, k))), pen=0, look=(-.6, .5), lids=lerp(.44, .75, k), blink=1 if t > d8.at(3) else 0, tilt=n)
    vignette(c, .36)
def s_d9(c, t, u, d):
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 820): dawn17(c, t, sx=150); him17(c, 212, 800, 128, t, cup=(.78, 2.15), mood='calm', look=(1, .1)); doris(c, t, 872, 792, 126, d9, write=1 if u < 1.5 else 0, look=(-.4, .9) if u < 1.5 else (-1, 0), lids=.58 if u < 1.5 else .44)
    vignette(c, .32)
def s_a9(c, t, u, d):
    """Zip."""
    y1, y2 = a9.at(0), a9.at(1); n = 34 * sum(math.sin(math.pi * clamp((t - q) / .24)) for q in (y1, y2, y2 + .26)); z = ease(ramp(t, a9.at(3), a9.at(4) + .22)); ar = ease(ramp(t, a9.at(2) - .05, a9.at(3) - .02)); hx = lerp(-.34, .52, z)
    with Cam(c, 1.0 + .08 * ease(u / d), 540, 800):
        dawn17(c, t, dx=-60, sx=150, tree=None, train=True); him17(c, 540, 800 + n, 184, t, mood='happy' if t < a9.at(2) else 'calm', look=(0, 0), arm=(lerp(1.3, hx, ar), lerp(2.6, .62, ar)) if ar > .02 else None, bend=-1); slice17(c, 652, 628 + n, 112, 1.35)
        if z > .02: line(c, [(540 - .30 * 184, 800 + n + .50 * 184), (540 + lerp(-.30, .30, z) * 184, 800 + n + .50 * 184)], 20, INK); [line(c, [(540 + (-.27 + .09 * i) * 184, 800 + n + .455 * 184), (540 + (-.27 + .09 * i) * 184, 800 + n + .545 * 184)], 7, rgb('C9D0EE')) for i in range(7) if -.27 + .09 * i < lerp(-.30, .30, z)]
        if ar > .9: sleeve(c, (540 + .95 * 184, 800 + n + 1.75 * 184), (540 + hx * 184, 800 + n + .62 * 184), 184, -1)
        v = (t * .8) % 1; oval(c, 700, lerp(700, 830, v) + n, 13, 19); fillc(c, 'BFE4FF', (1 - v) * ramp(t, a9.at(2), a9.at(2) + .3))
    vignette(c, .32)
def s_d10(c, t, u, d):
    """There it is."""
    with Cam(c, 1.0 + .16 * ease(u / d), 540, 740): dawn17(c, t, dx=-150, sx=930, tree=None, train=False); doris(c, t, 540, 800, 280, d10, look=(-.5, 0), over=1, brow=ease(ramp(t, d10.at(1), d10.at(1) + .2)), lids=.50)
    vignette(c, .42)
def s_look(c, t, u, d):
    """Nature is beautiful."""
    k = ease(ramp(u, .02, .24)); hs = shake(t, LAND, 26, 5, 38); sw = t > LAND
    with Cam(c, 1.0 + .04 * ease(u / d), 540, 820, 0, hs):
        dawn17(c, t, sx=508, tree=640, sun=150)
        q = t - LAND; (tire17(c, 560 - 520 * out_cubic(q / 1.1), 1000 - 60 * abs(math.sin(q * 8)) * math.exp(-q * 2.5), 34, -q * 11) if q > 0 else None); him17(c, 196, 850, 126, t, mood='happy' if not sw else 'shock', look=(1.0, -.5) if not sw else (1.2, .3), arm=(lerp(1.0, 1.52, k), lerp(2.4, -.62, k)), bend=-1); doris(c, t, 878, 812, 126, look=(-1, .1), lids=.46, blink=1 if LAND + .30 < t < LAND + .42 else 0)
    vignette(c, .32)
def s_d11(c, t, u, d):
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 780):
        dawn17(c, t, dx=-150, sx=930, tree=None, train=False); [puff(c, (i * 173 + t * 60) % 1200 - 60, 980 - 50 * (i % 4) - 40 * u, 70 + 14 * (i % 3), rgb('E8B080'), .28) for i in range(9)]; doris(c, t, 540, 790, 214, d11, look=(-.6, 0), over=1, lids=.52); R = random.Random(6); [(c.save(), c.translate(R.uniform(0, W), (R.uniform(300, 1300) + 150 * t) % 1300), c.rotate(t * R.uniform(1, 4)), oval(c, 0, 0, 13, 6), fillc(c, '8A5A3E', .9), c.restore()) for _ in range(9)]
    vignette(c, .36)
def s_fine(c, t, u, d):
    """He gives up."""
    k = ease(ramp(u, .05, .40)); s_ = t > a11.at(1) - .1
    with Cam(c, 1.0 + .08 * ease(u / d), 540, 800): dawn17(c, t, dx=-60, sx=150, tree=None, train=True); him17(c, 540, 790 + 26 * k, 186, t, cup=(1.05, 2.15), mood='sad', look=(0, .9) if not s_ else (-.9, .1), tilt=-.04 * k, talk=0, blink=1 if .15 < u < .45 else 0); slice17(c, 654, 616 + 26 * k, 112, 1.35)
    vignette(c, .32)
NOTES = [('1. CAR IN TREE', 'E8384F'), ('2. TRAIN', '2A3F8A'), ('3. RAN AT TRAIN (GOOD)', '2A3F8A'), ('4. CALLED (GOOD)', '2A3F8A'), ('5. PIZZA. PEPPERONI. :(', '2A3F8A')]
def s_d12(c, t, u, d):
    """The last line of her page."""
    k = ramp(u, .02, .95); tail = '6. STOPPED TO READ:'
    with Cam(c, 1.0 + .14 * ease(u / d), 560, 900): dawn17(c, t, sx=930, tree=None, train=False); wash(c, (.10, .05, .16), .28); arm17(c, (-120, 1900), (120, 1230), 300, 1); px, py = notes17(c, t, NOTES, k, tail); w = 7 * math.sin(t * 33) if k < 1 else 0; pencil17(c, px + 6 + w, py + 6 + w * .5, 330, .62); arm17(c, (1260, 1980), (px + 250, py + 196), 290, -1)
    vignette(c, .32)

# ---------------- 12:31 ----------------
def s_end(c, t, u, d):
    """What it said. Then the ten minutes until the train, in one second, and one is back at the beginning."""
    q = t - LAST; k = ease(ramp(q, .10, .42)) * (1 - ease(ramp(q, 1.10, 1.32))); z = lerp(1.04 + .05 * ease(ramp(u, 0, LAST - START['s_end'])), 4.3, k); sx, sy, sw = 846, 1310, 350; px, py = sx, sy - sw * 2.62 + sw * 1.26 + sw * .20
    off = t > DIE; fl = 0 if off else (.3 if DIE - .22 < t < DIE - .12 else 1); ff = ramp(t, FFWD, TOTAL - .03); g = ease(ramp(ff, .30, 1)); lit = .60 + .40 * fl if not off else lerp(.42, 1.0, g); rd = u * 2.2; gone = ff > .10; rn = ease(ramp(ff, .10, .52)); cx = 430
    fx, fy = lerp(600, px, k), lerp(880, py, k)
    with Cam(c, z, fx, fy, lerp(0, 540 - px, k), lerp(0, 760 - py, k)):
        track17(c, t, 'night', g, signs=False); soft(c, 840, 900, 420, 520, rgb('FFF0C0'), .22 * fl); ls = lerp(60, 430, ramp(ff, .55, 1) ** 2.2)
        if ff > .55: loco17(c, 540, lerp(790, 1235, ramp(ff, .55, 1) ** 2.2), ls, t, face=0)
        stopsign17(c, sx, sy, sw, lit, glow_=fl * .6 + g); nightcar(c, cx, 1312, 560, lights=fl, beam=fl > .5, shade=.10 + .25 * off, cabin=.7 * gone)
        if not gone:
            hx, hy = cx + 28, 1312 - .385 * 560; look = (1.0, -.7 + .5 * ((rd * .5) % 1)) if q < 1.1 else (.3, 1.1); mood = 'calm' if q < .15 else 'scared' if t < DIE else 'shock'; line(c, [(hx - 46, hy + 74), (hx + 40, hy + 78)], 50, INK); line(c, [(hx - 46, hy + 74), (hx + 40, hy + 78)], 33, mix(TEAL, INK, .3 * off)); head(c, hx + 14, hy - 4, 62, mood=mood, look=look, halo=False, talk=.5 * abs(math.sin(t * 12)) if u < LAST - START['s_end'] else 0)
        else:      # out, away from the car, and when the light comes: towards it and away from the tracks
            w = t * 34; go = ramp(ff, .70, 1); r_ = 1 if rn < 1 or go > 0 else 0; hero(c, lerp(lerp(cx + 60, 930, rn), 1010, go), lerp(1320, 1150, go), lerp(320, 262, go), feet=((.17 * math.sin(w) * r_ - .05, -.10 * max(0, math.cos(w)) * r_), (-.17 * math.sin(w) * r_ + .05, -.10 * max(0, -math.cos(w)) * r_)), hands=((-.16, .06), (.18, .02)) if r_ else ((-.17, .18), (.13, -.25)), lean=.2 * r_, pack=False, mood='scared' if r_ else 'calm', look=(1, 0) if rn < 1 else (-1, -.3))
        dots17(c, 540, 770, lerp(16, 120, g ** 2), 1) if .01 < g and ff < .6 else None; glow(c, 540, lerp(740, 900, g ** 3), 300 + 1100 * g, rgb('FFF6D8'), .55 * g) if g > .01 else None
    tape17(c, 176, 384, 92, 1, (ff > 0) * (.55 + .45 * (math.sin(t * 16) > -.3))); wash(c, (1, .98, .90), .16 * g ** 5); vignette(c, .44 * (1 - .3 * g))

SHOTS = [(0, s_hit), (hook.at(6) - .10, s_her), (made.t0 - .06, s_made), (made.at(5) - .10, s_explain), (d1.t0 - .06, s_sir), (d1.at(1) - .08, s_tree), (a1.t0 - .04, s_undo), (d2.t0 - .04, s_d2), (a2.t0 - .04, s_brake), (a2.at(2) - .06, s_mile), (a2.at(11) - .06, s_18), (d3.t0 - .04, s_d3), (a3.t0 - .04, s_ran), (d4.t0 - .04, s_which),
         (a4.at(8) - .08, s_fly), (a4.at(17) - .06, s_other), (d5.t0 - .04, s_d5), (a5.t0 - .04, s_sign), (a5.at(13) - .08, s_board), (d6.t0 - .04, s_d6), (a6.t0 - .04, s_out), (a6.at(3) - .06, s_sight), (a6.at(9) - .08, s_left), (a6.at(16) - .08, s_pizza), (d7.t0 - .04, s_d7), (a7.t0 - .04, s_a7), (d8.t0 - .04, s_d8),
         (d9.t0 - .04, s_d9), (a9.t0 - .04, s_a9), (d10.t0 - .04, s_d10), (a10.t0 - .04, s_look), (d11.t0 - .04, s_d11), (a11.t0 - .04, s_fine), (d12.t0 - .04, s_d12), (end.t0 - .04, s_end)]
START = {f.__name__: a for a, f in SHOTS}
STARTS = [a for a, _ in SHOTS] + [TOTAL]
NIGHT = {'s_hit': 41, 's_undo': 41, 's_brake': 40, 's_mile': 40, 's_18': 40, 's_ran': 40, 's_fly': 41, 's_other': 41, 's_sign': 34, 's_board': 35, 's_out': 32, 's_sight': 32, 's_left': 32, 's_pizza': 32, 's_end': 31}      # minutes after midnight
def minute(t):
    """Morning in every question, and a little earlier in every answer."""
    if t > FFWD: return 31 + 10 * ramp(t, FFWD, TOTAL - .06) ** 1.3
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); at = lambda j: float(NIGHT.get(SHOTS[j][1].__name__, 446 + STARTS[j] * 6 / TOTAL)); now = at(i)
    return now if i == 0 else lerp(at(i - 1), now, ease(ramp(t, STARTS[i], STARTS[i] + .24))) if abs(now - at(i - 1)) > 20 else now

def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; SUNNY[0] = 0.0 if f.__name__ in NIGHT else 1.0
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore()
    if f is not s_made: night_clock(c, minute(t), M0, M1, 1 - ramp(t, LAST + .10, LAST + .30) * (1 - ramp(t, LAST + 1.14, LAST + 1.30)))
    draw_caption(c, CH, t, CAP_Y)

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/ep17_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
