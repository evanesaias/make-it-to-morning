"""Episode 14: the antlers. A moose blocks the trail for a whole night, and every now and then it does something no moose does: it reads along, it checks its watch. At 3 AM its antlers fall off, he tries them on, and at sunrise the moose is a man again who has been standing here since 1991.
Now the next hiker says the first line of the film. What gives it away before that: the tag on the antler says FREE, the moose looks up at its own antlers and wiggles its brows, it has a moustache and a digital watch that blinks 12:00, and at 3 AM it pushes the antlers over to him with its nose.
Nobody explains it. First and last picture are the same picture with everybody one place further."""
import sys
from assets_moose import *
from assets_ice import topdown, sun_, rays
from assets_desert import timer3

PLAN = [('hook', 0, .30), ('call', .08, .34), ('wait', .10, 1.05), ('title', .08, .40), ('signs', .10, .36), ('q1', .08, 1.60), ('a1', 0, .34), ('tree', .08, .36), ('mid', .14, .80), ('three', .14, .36), ('law', .08, .36), ('try', .10, .95), ('sun', .16, .40), ('guy', .10, .50), ('hoof', .10, 1.30), ('end', .12, 1.20)]
L, TOTAL = timeline('ep14', PLAN)
CH = caption_chunks(L); SAY['guy'] = rgb('FF9AD5'); SAY['hiker'] = rgb('8DE0C2')
hook, call, wait, title, signs, q1, a1, tree, mid, three, law, try_, sun, guy, hoof, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and ch['t0'] > hook.at(6) - .10: ch['col'] = EMBER
join_caption(CH, 'mid', 2); join_caption(CH, 'signs', 2, start=1)      # "think about that" alone would say the opposite, "its hump goes up" something odd
M0, M1 = 1014, 1916      # 4:54 PM, sunset in Moose, Wyoming, on Dec 30; 7:56 AM, sunrise
FLASH = sun.t0 - .10; POOF = hoof.at(5) + .62; DAY = end.t0 - .62
minute = clock([(0, 1014), (call.t1, 1015), (wait.t0, 1016), (wait.t1 + .95, 1241), (title.t1, 1242), (signs.t0, 1243), (q1.t1, 1246), (a1.t1, 1249), (tree.t0, 1250), (tree.at(10), 1252), (tree.t1, 1290), (mid.t0 - .12, 1291), (mid.t0 + .16, 1440), (mid.t1 + .7, 1441), (three.t0 - .14, 1442), (three.t0 + .10, 1620), (three.t1, 1621), (law.t1, 1624), (try_.t1 + .7, 1629), (FLASH - .02, 1630), (FLASH, 1916), (TOTAL, 1918)])
def dim(c, a, col=(.03, .03, .10)): wash(c, col, a)
def night(t): return 'night' if t < mid.t0 - .1 else 'late'
def block(c, t, lit=.86, x=540, y=1290, s=700, tag=True, asize=2.25, **k):
    """The moose, right where it always stands."""
    moose_front(c, x, y, s, t, lit, asize=asize, **k); a = k.get('ant', (1, 1))
    if tag and a[1] > .5: tx, ty = tag_at(x, y - s * (.845 + k.get('hy', 0)), s * .128, 1, asize); tag14(c, tx, ty, s * .125, t, lit)
def close(c, t, lit=.66, x=540, y=960, r=180, **k): block(c, t, lit, x, y + .845 * r / .128, r / .128, **k)
def star_(c, x, y, r, a=1.0):
    path(c, ('M', x, y - r), ('C', x + r * .12, y - r * .12, x + r * .12, y - r * .12, x + r, y), ('C', x + r * .12, y + r * .12, x + r * .12, y + r * .12, x, y + r), ('C', x - r * .12, y + r * .12, x - r * .12, y + r * .12, x - r, y), ('C', x - r * .12, y - r * .12, x - r * .12, y - r * .12, x, y - r), 'Z'); fillc(c, (1, 1, .92), a)
def heap14(c, x, y, w, h, lit=.8):
    """A little hill of fresh snow on whatever stands still."""
    if h < 2: return
    path(c, ('M', x - w, y), ('C', x - w * .9, y - h * .9, x - w * .3, y - h * 1.15, x, y - h), ('C', x + w * .4, y - h * 1.2, x + w * .95, y - h * .7, x + w, y), ('C', x + w * .5, y + h * .16, x - w * .5, y + h * .16, x - w, y), 'Z'); fill_stroke(c, mt('F6F9FF', lit), max(4, w * .06), mink(lit))

# ---------------- in the way ----------------
def s_block(c, t, u, d):
    """The picture everything comes back to."""
    with Cam(c, punch(u, .05) + .03 * u / d, 540, 1000):
        on_trail(c, 'dusk'); block(c, t, .88, step=.4 * math.sin(t * 2), chew=t * 6, steam=.9, look=(0, .5))
    from_behind(c, 540, 1590 - 14 * ease(ramp(u, .2, .9)), 190, t, 'him', .95, tilt=-.05 * ease(ramp(u, .5, 1.1))); vignette(c, .42)
def s_ants(c, t, u, d):
    """It looks up at them. It looks at him. It wiggles its brows."""
    a = hook.at(10) - .04; up = 1 if .16 < u < .84 else 0; w = math.sin(t * 17) if u > .92 else 0
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 900):
        on_trail(c, 'dusk', x=-160, y=-90); dim(c, .16); close(c, t, .94, 540, 930, 178, asize=1.86, look=(.0, -1.2 if up else .25), lids=.05 if up else .16, brow=.7 * w, sheen=(ramp(t, a, a + .5), ramp(t, a + .10, a + .6)), steam=.5)
        for q, x, y in ((.12, 210, 580), (.24, 880, 560), (.36, 330, 480), (.46, 780, 710)): v = ramp(t, a + q, a + q + .42); star_(c, x, y, 64 * math.sin(math.pi * v), 1) if 0 < v < 1 else None
    vignette(c, .45)
def s_dusk(c, t, u, d):
    """There it goes."""
    k = ease(ramp(u, .15, d - .35)); sx, sy = 372, lerp(560, 900, k); sk = trail14('dusk', sky=False)
    with Cam(c, 1.10 - .08 * ease(u / d), 540, 900):
        P = T14['dusk']; vgrad(c, [(i / 3, q) for i, q in enumerate(P['sky'])], 0, 910, W, H); c.rectangle(-60, -60, W + 120, H + 120); glow(c, sx, sy, 620, rgb('FFD08A'), .85); c.new_path(); c.arc(sx, sy, 96, 0, 2 * math.pi); fillc(c, 'FFF1C4'); [line(c, [(sx - 260 - 60 * i, sy - 46 + 46 * i), (sx - 90 - 30 * i, sy - 46 + 46 * i)], 10, rgb('FFD08A'), .35) for i in range(3)]
        c.set_source_surface(sk, -160, -150); q = c.get_source(); q.set_extend(cairo.EXTEND_PAD); c.paint(); wash(c, rgb('FFB47C'), .16 * (1 - k)); block(c, t, lerp(.62, .44, k), 540, 1130, 330, steam=.6); hero(c, 540, 1300, 200, look=(0, -1), mood='calm', pack=True)
    wash(c, (.04, .03, .16), .22 * k); vignette(c, .44)
def s_car(c, t, u, d):
    """So close."""
    k = out_back((t - call.at(3)) / .26, 1.8)
    with Cam(c, 1.02 + .05 * ease(u / d), 560, 1060):
        cross_view(c, 'dusk', 620); car(c, 900, 1262, 640, lights=.8, beam=False, cover=.9, t=t, shade=.10); moose_side(c, 545, 1268, 400, t=t, lit=.88, face=-1, look=.4, steam=.8, tag=True); hero(c, 112, 1266, 330, mood='sad' if u > 1.6 else 'calm', look=(1.2, -.3), hands=((-.14, .19), (.15 + .10 * k * (u < 3.4), .02 if k > .5 else .19)))
        if k > .05:
            with Cam(c, max(.02, k), 858, 780): rrect_(c, 690, 724, 336, 104, 50, EMBER, 11); text(c, 'YOUR CAR', 858, 796, 66, PAPER); poly(c, [(850, 826), (900, 826), (890, 876 + 8 * math.sin(t * 9))]); fill_stroke(c, EMBER, 9)
    vignette(c, .42)
def snowfield(c, y0, P, seed=0.0, dip=None):
    e = lambda x: y0 + 12 * math.sin(x / 150 + seed) + 7 * math.sin(x / 57); Q = [(x, e(x)) for x in range(-80, W + 90, 10)]; poly(c, Q + [(W + 90, H + 60), (-80, H + 60)]); lgrad(c, 0, y0, 0, H, ((0, mix(rgb(P['cap']), rgb(P['top'][0]), .4), 1), (.12, P['top'][0], 1), (1, P['top'][1], 1))); c.fill(); line(c, Q, 12, rgb(P['cap'])); return e
def s_deep(c, t, u, d):
    """One step off the trail."""
    a = call.at(11) - .04; dn = ease(ramp(t, a, a + .20)); y0 = 1080; q = t - a; walk = min(1, max(0, u / max(.05, a - call.at(8) + .1))); x = lerp(170, 430, ease(walk)); ph = u * 11
    with Cam(c, 1.0 + .06 * ease(u / d), 480, 1000, 0, shake(t, a + .06, 12)):
        cross_view(c, 'dusk', 900, dy=-190); P = T14['dusk']; wig = 14 * math.sin(t * 15) if q > .45 else 0; e = snowfield(c, y0, P); yy = e(430) + 26
        him = lambda: hero(c, x, yy + 8 + 455 * dn, 540, feet=((.07 * math.sin(ph), -.04 * max(0, math.cos(ph))), (-.07 * math.sin(ph), -.04 * max(0, -math.cos(ph)))) if q < 0 else ((-.05, 0), (.05, 0)), hands=((-.15, .16), (.15, .16)) if q < 0 else ((-.30, -.40 + wig / 540), (.30, -.40 - wig / 540)), mood='calm' if q < 0 else 'shock', look=(1, 0))
        if q < 0: him()
        else:
            oval(c, x, yy, 176, 34); fillc(c, mix(rgb(P['wall'][0]), rgb(P['wall'][1]), .35)); c.save(); c.new_path(); c.move_to(x - 172, yy); c.line_to(x - 172, -200); c.line_to(x + 172, -200); c.line_to(x + 172, yy); c.curve_to(x + 150, yy + 44, x - 150, yy + 44, x - 172, yy); c.close_path(); c.clip(); him(); c.restore()
            [(oval(c, x + 188 * math.cos(b), yy + 38 * math.sin(b), 44 + 8 * math.sin(b * 5), 20 + 4 * math.sin(b * 3)), fillc(c, rgb(P['cap']))) for b in [math.pi * i / 9 for i in range(10)]]; snowpuff(c, x, yy, q, 1.3)
        close(c, t, .9, 905, 720, 116, look=(-1, .5) if q > 0 else (-1, 0), lids=.3 if q < .3 else .05, tilt=-.06, brow=.6 if q > .3 else 0, steam=.4)
    vignette(c, .42)
def s_rule(c, t, u, d):
    """Two readers."""
    m = ramp(t, call.at(20) - .04, call.at(20) + .30); nod = 16 * abs(math.sin((t - call.at(20)) * 7)) if t > call.at(20) + .1 else 0
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 900):
        on_trail(c, 'dusk'); dim(c, .24); close(c, t, .92, 860, 640 + nod, 150, look=(-1.0, .9), lids=.18, tilt=-.10, chew=t * 7, asize=2.0, tag=False); leaflet(c, 380, 850, .92, -.045 + .01 * math.sin(t * 2), m); sleeve(c, (-120, 1980), (70, 1064), 260, 1, TEAL, EMBER); sleeve(c, (950, 2000), (722, 1046), 260, -1, TEAL, EMBER)
    vignette(c, .42)
def s_still(c, t, u, d):
    """Four hours in two seconds."""
    k = ease(ramp(t, wait.t0 + .18, wait.t1 + .80)); lit = lerp(.88, .64, k); mv = 4 * k * (1 - k)
    with Cam(c, 1.0 + .04 * ease(u / d), 540, 1000):
        on_trail(c, 'dusk', 'night', k); moon(c, lerp(-140, 860, k), 640 - 330 * math.sin(math.pi * lerp(.06, .62, k)), 58) if k > .02 else None; block(c, t, lit, blink=1 if d - .42 < u < d - .30 else 0, look=(0, .5), steam=.7); r = 700 * .128; hy = 1290 - 700 * .845
        for sd in (-1, 1): heap14(c, 540 + sd * 176, hy - 172, 66, 44 * k, lit)
        heap14(c, 540, hy - 80, 58, 54 * k, lit); snow(c, t * 2.4, .5, 1.6, .20 + .75 * mv)
    from_behind(c, 540, 1576, 190, t, 'him', lerp(.95, .74, k)); heap14(c, 540, 1576 - 226, 120, 92 * k, lerp(.95, .8, k)); vignette(c, .42)
def s_title(c, t, u, d):
    with Cam(c, 1.08 - .07 * ease(u / d), 540, 1200): on_trail(c, 'night', y=-20); glow(c, 540, 1060, 620, rgb('BFD0FF'), .55); c.new_path(); c.arc(540, 1060, 268, 0, 2 * math.pi); fillc(c, 'EEF2FF'); [(c.new_path(), c.arc(540 + x, 1060 + y, q, 0, 2 * math.pi), fillc(c, 'CFD8F4')) for x, y, q in ((-150, -120, 44), (140, 70, 56), (170, -110, 28), (-170, 90, 30))]; block(c, t, .10, 540, 1980, 1080, lids=.3, watch=True, wlit=.8)
    with Cam(c, .97, CX, 540): title_words(c, u, 540)
    vignette(c, .5)

# ---------------- three signs ----------------
def s_ears(c, t, u, d):
    """One."""
    a = signs.at(2) - .02; k = out_back(ramp(t, a, a + .16), 1.4)
    with Cam(c, 1.0 + .10 * ease(u / d), 540, 900, 0, 0): on_trail(c, 'night', y=-90); dim(c, .22); close(c, t, .80, 540, 960, 186, asize=1.78, ears=clamp(k), brow=-clamp(k), lids=lerp(.30, .12, clamp(k)), steam=.5, look=(0, .2)); [line(c, [(540 + s_ * (250 + 40 * i), 800 - 60 * i + 30 * abs(i - 1)), (540 + s_ * (320 + 40 * i), 770 - 72 * i + 30 * abs(i - 1))], 13, PAPER, (1 - (t - a) / .35)) for s_ in (-1, 1) for i in range(3)] if 0 < t - a < .35 else None
    vignette(c, .5)
def s_hump(c, t, u, d):
    """Two."""
    a = signs.at(9) - .04; k = out_back(ramp(t, a, a + .22), 2.4)
    with Cam(c, 1.06 + .10 * ease(u / d) + .05 * (1 if t > a else 0) * (1 - ramp(t, a, a + .3)), 560, 760): cross_view(c, 'night', 760, dy=90); moose_side(c, 440, 1362, 640, t=t, lit=.84, hackles=max(0, k), ears=1, brow=-1, look=.5, steam=.6, tag=False)
    vignette(c, .5)
def s_lick(c, t, u, d):
    """Three."""
    k = ramp(t, signs.at(13) - .10, signs.at(15) + .34)
    with Cam(c, 1.06 + .10 * ease(u / d), 540, 1040): on_trail(c, 'night', y=-90); dim(c, .22); close(c, t, .82, 540, 900, 200, asize=1.7, ears=1, brow=-1, lids=.14, lick=k if 0 < k < 1 else 0, look=(0, .3))
    vignette(c, .5)
def s_hungry(c, t, u, d):
    """He has brought a carrot."""
    a = signs.at(18) + .02; k = ease(ramp(t, a, a + .22)); out_ = ease(ramp(u, -.05, .28))
    with Cam(c, 1.02 + .05 * ease(u / d), 540, 950):
        on_trail(c, 'night'); dim(c, .12); close(c, t, .82, 760, 700, 140, ears=1, brow=-1, lids=.16, look=(-.9, .8), tilt=-.04); hx, hy = lerp(300, 520, out_) - 40 * k, lerp(1240, 1010, out_) + 30 * k
        bust(c, 250, 1080, 140, t, hands=((-1.0, 3.2), ((hx - 250) / 140, (hy - 1080) / 140)), mood='happy' if k < .5 else 'scared', look=(1, -.6), halo=False); carrot(c, hx + 46, hy - 50, 150, -2.36 + .55 * k, .9, -k); sleeve(c, (250 + 115, 1080 + 245), (hx, hy), 140, -1)
    vignette(c, .48)
def s_charge(c, t, u, d):
    """Snort."""
    k = ease(ramp(u, 0, .45))
    with Cam(c, 1.04 + .12 * ease(u / d), 560, 1060, 3 * noise(t * 9) * k, 3 * noise(t * 8, 2) * k): cross_view(c, 'night', 500); moose_side(c, 340, 1268, 520, t=t, lit=.84, hackles=1, ears=1, brow=-1, head_down=k, steam=1.4 * k, scrape=k); [puff(c, 330 + 520 * .255 - 60 - 130 * ((t * 2.2 + i / 5) % 1), 1256 - 60 * ((t * 2.2 + i / 5) % 1), 14 + 26 * ((t * 2.2 + i / 5) % 1), (1, 1, 1), .7 * k * (1 - (t * 2.2 + i / 5) % 1)) for i in range(5)]; hero(c, 1000, 1266, 330, facing=-1, mood='shock', look=(-1.2, -.2), hands=((-.20, -.05), (.20, -.05)), lean=-.05)
    vignette(c, .5)
def s_ab(c, t, u, d):
    """The question hangs on the antlers."""
    a = a1.t0 - .02; q = t - a; done = q >= 0; in0, in1 = out_back((t - q1.at(1) + .06) / .24, 1.6), out_back((t - q1.at(4) + .10) / .24, 1.6); g = ramp(t, a, a + .24)
    with Cam(c, 1.0 + .03 * ease(u / d), 540, 900, 0, shake(t, a, 10)):
        on_trail(c, 'night', y=-90); dim(c, .30); close(c, t, .86, 540, 965, 168, asize=1.98, ears=1, brow=-1, lids=.16, look=(0, .3), tag=False, steam=.6, lab=(('STAND', 'TALL') if in0 > .4 else None, ('RUN',) if in1 > .4 else None), badge=('A' if in0 > .4 else None, 'B' if in1 > .4 else None), good=(0, g if done else 0), bad=(g if done else 0, 0))
        if not done and t > q1.t1: timer3(c, 540, 470, clamp((t - q1.t1) / (a - q1.t1)))
        if done: burst14(c, 860, 660, 330, .30 * (1 - ramp(q, .1, .7)), 14, SUN_L, t)
    vignette(c, .46)
def s_board(c, t, u, d):
    """He should have read it on the way in."""
    b, l_, m = a1.at(1) - .05, a1.at(5) - .06, a1.at(10) - .04; P_ = ((312, 538), (768, 538), (540, 960)); k1, k2 = ease(ramp(t, l_, l_ + .24)), ease(ramp(t, m, m + .26)); x, y = [lerp(lerp(P_[0][i], P_[1][i], k1), P_[2][i], k2) for i in (0, 1)]; on = lambda q0, q1_: out_back(ramp(t, q0, q0 + .22), 1.7) * (1 - ramp(t, q1_, q1_ + .15))
    with Cam(c, lerp(1.04, 1.10, ease(u / d)), lerp(540, x, .30), lerp(760, y, .22)):
        on_trail(c, 'night'); c.save(); c.translate(0, -150); noticeboard(c, t, (on(b, l_), on(l_, m), on(m, 99)), .95); c.restore(); spot(c, x, y, 400 + 40 * k2, .62, .42, (.02, .02, .09), .12)
    vignette(c, .42)
def runner(ph, s=1.0): return ((.17 * math.sin(ph), -.12 * max(0, math.cos(ph))), (-.17 * math.sin(ph), -.12 * max(0, -math.cos(ph)))), ((-.16 * math.sin(ph) - .02, .10), (.16 * math.sin(ph) + .02, .08))
def s_chase(c, t, u, d):
    """Behind a tree, he says. This one will do."""
    v = 560; X = 60 + v * u; hide = ease(ramp(u, d - .62, d - .24)); ph = u * 19; tx = 60 + v * d + 610 - X; f, h = runner(ph); hx = lerp(560, 700, ease(u / d)); hx = lerp(hx, tx + 10, hide); mx = lerp(-60, 210, ease(ramp(u, 0, d * .8))) - 60 * hide
    with Cam(c, 1.04, 560, 1060, 0, 7 * noise(t * 11)):
        cross_view(c, 'night', X)
        for i in range(8): yy = 470 + 97 * i; xx = W + 200 - ((t * (2300 + 170 * (i * 3 % 5)) + i * 733) % 2100); line(c, [(xx, yy), (xx + 150 + 40 * (i % 3), yy)], 5, (1, 1, 1), .20)
        def him(): hero(c, hx, 1268 - 14 * abs(math.sin(ph)), 350, feet=f, hands=h, lean=.18 * (1 - hide), mood='shock', look=(.6, 0), facing=1)
        him() if hide > .35 else None; trunk14(c, tx, 1300, 210, 1500, .80, 5); him() if hide <= .35 else None
        moose_side(c, mx, 1272, 470, ph=u * 13, gallop=1, t=t, lit=.84, hackles=1, ears=1, brow=-1, head_down=.75, steam=1.2)
        for i in range(9): w = (t * 2.4 + i / 9) % 1; puff(c, mx - 120 - 260 * w + 40 * (i % 3), 1262 - 70 * w * (1 + i % 2), 16 + 34 * w, (1, 1, 1), .7 * (1 - w))
    vignette(c, .46)
def lap14(t, t0):
    """Angles of the two around the tree. He is so much faster that he ends up behind the moose."""
    u = max(0, t - t0); wm, wh = 2.5, 5.0; cu = 1.86; m0 = -2.5
    if u < cu: return m0 + wm * u, m0 + 1.05 + wh * u, 0
    q = u - cu; return m0 + wm * cu + 3.6 * q, m0 + wm * cu + 3.6 * q + (1.05 + (wh - wm) * cu) + .0 * q, ease(ramp(q, 0, .2))
def s_round(c, t, u, d):
    """From above one sees who is chasing whom."""
    am, ah, sw = lap14(t, tree.t0 - .06); cx, cy, R0 = 540, 850, 322
    with Cam(c, 1.0 + .03 * ease(u / d), cx, cy):
        P = T14['night']; lgrad(c, 0, 0, 0, H, ((0, P['top'][0], 1), (1, mix(rgb(P['top'][0]), rgb(P['top'][1]), .7), 1))); c.rectangle(-80, -80, W + 160, H + 160); c.fill(); R = random.Random(5)
        for i in range(60): x, y, L_ = R.uniform(-60, W), R.uniform(0, H), R.uniform(80, 260); c.new_path(); c.move_to(x, y); c.curve_to(x + L_ * .3, y - 14, x + L_ * .7, y - 10, x + L_, y + 6); c.set_source_rgba(1, 1, 1, R.uniform(.10, .26)); c.set_line_width(R.uniform(6, 14)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        c.new_path(); c.arc(cx, cy, R0, 0, 2 * math.pi); c.set_source_rgba(*rgb(P['wall'][0]), .85); c.set_line_width(156); c.stroke(); c.new_path(); c.arc(cx, cy, R0, 0, 2 * math.pi); c.set_source_rgba(*mix(rgb(P['wall'][0]), rgb(P['top'][0]), .5), 1); c.set_line_width(120); c.stroke(); soft(c, cx + 30, cy + 40, 250, 250, (.04, .05, .20), .50); trunk_top(c, cx, cy, 158, .95)
        for a_, col in ((am, 1), (ah, 1)):
            for i in range(6): w = (t * 2.6 + i / 6) % 1; b = a_ - .25 - .7 * w; puff(c, cx + math.cos(b) * (R0 + 30 * math.sin(i * 2)), cy + math.sin(b) * (R0 + 30 * math.sin(i * 2)), 12 + 26 * w, (1, 1, 1), .7 * (1 - w))
        mx, my = cx + math.cos(am) * R0, cy + math.sin(am) * R0; moose_top(c, mx, my, 480, am + math.pi / 2 - .08, t, .95, look=.32 if sw < .5 else .75 + .1 * math.sin(t * 9), ph=t * 13, worry=sw); hx, hy = cx + math.cos(ah) * (R0 + 4), cy + math.sin(ah) * (R0 + 4); topdown(c, hx, hy, 150, ah + math.pi / 2, t, 1.0, 1.0)
        if sw > .2: k = out_back(sw, 2); text(c, '!', mx + math.cos(am) * 196, my + math.sin(am) * 196 + 50, 170 * max(.02, k), EMBER, stroke=20)
    vignette(c, .45)
def s_evening(c, t, u, d):
    """Truce."""
    pant = abs(math.sin(t * 5))
    with Cam(c, 1.02 + .05 * ease(u / d), 540, 980, 0, -110): cross_view(c, 'night', 1240); close(c, t, .80, 810, 760, 118, lids=.55, mouth=.5 * pant, brow=.5, tilt=.10, steam=1.0, ears=.4, look=(-.4, .5)); trunk14(c, 520, 1330, 250, 1700, .86, 3); sit(c, 262, 1318, 400, t, hug=1.0, mood='tired', talk=.7 * pant, look=(.4, .3)); [breath(c, 262, 1050, 90, t + .7 * i, 1.4, .5) for i in range(2)]
    vignette(c, .46)

# ---------------- the watch ----------------
def s_watch(c, t, u, d):
    """Beep beep."""
    a = mid.at(4) - .06; k = ease(ramp(t, a, a + .30)); z_ = ease(ramp(t, mid.at(6) - .10, mid.at(6) + .36)); z = math.exp(lerp(0, math.log(4.3), z_)); s = 760; px, py = 540 + .1024 * s, 1290 - .4146 * s
    on = 1 if z_ < .5 or (t - mid.at(6) - .1) % .8 < .64 else 0
    with Cam(c, 1.0 + .02 * u / d, 540, 960):
        c.translate(lerp(px, 540, z_), lerp(py, 830, z_)); c.scale(z, z); c.translate(-px, -py); on_trail(c, 'late'); heap14(c, 540, 1290 - 760 * .845 - 86, 62, 40, .6); block(c, t, .66, 540, 1290, s, lift=k, look=(.7 * k, 1.1 * k), lids=.34, brow=.35 * k, wlab='12:00' if on else '', wlit=.95)
    vignette(c, .5)
def s_think(c, t, u, d):
    """No. Do not."""
    k = ease(ramp(t, mid.at(9), mid.at(10) + .2)); b = 1 if 1.30 < u < 1.42 or 1.56 < u < 1.66 else 0
    with Cam(c, 1.0 + .16 * ease(u / d), 540, 860): on_trail(c, 'late'); dim(c, .34); trunk14(c, 1010, 1700, 330, 2200, .55, 3); soft(c, 540, 900, 640, 700, rgb('CFF0EA'), .18); bust(c, 540, 880, 210, t, mood='calm' if u < 1.5 else 'scared', look=(lerp(1.4, 0, k), lerp(.4, 0, k)), blink=b, halo=False, hands=((-1.1, 3.3), (1.1, 3.3)))
    vignette(c, .52)

# ---------------- 3 AM ----------------
F1, F2 = three.at(4) - .10, three.at(5) + .02
def fallen(c, side, t, t0, x0, y0, x1, y1, r, lit=.72, asize=2.25):
    """One antler comes down. x0, y0: where it was; x1, y1: where it lies."""
    q = t - t0; T_ = .36
    if q < 0: return
    v = clamp(q / T_); b = 0 if q < T_ else 16 * math.exp(-(q - T_) * 9) * abs(math.sin((q - T_) * 16)); c.save(); c.translate(lerp(x0, x1, v), lerp(y0, y1, v * v) - b); c.rotate(side * lerp(0, 1.05, v)); antler(c, side, r * asize, lit); c.restore()
def s_drop(c, t, u, d):
    """Plop. Plop."""
    s = 700; r = s * .128; hy = 1290 - s * .845; sh = .06 * math.sin(t * 34) * (1 - ramp(t, F2 - .02, F2 + .15)) * ramp(t, F1 - .55, F1 - .35); done = ease(ramp(t, F2 + .30, F2 + .55))
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 980, 0, -110 + shake(t, F1 + .36, 9) + shake(t, F2 + .36, 11)):
        on_trail(c, 'late'); block(c, t, .70, 540, 1290, s, ant=(1 if t < F1 else 0, 1 if t < F2 else 0), tilt=sh, lids=lerp(.3, .1, done), blink=1 if F1 < t < F2 + .30 else (1 if done > .5 and u < d - .3 else 0), brow=.5 * done, steam=.6 + 1.2 * done * (1 - ramp(t, F2 + .9, F2 + 1.3)))
        fallen(c, -1, t, F1, 540 - .44 * r, hy - .74 * r, 300, 1356, r); fallen(c, 1, t, F2, 540 + .44 * r, hy - .74 * r, 790, 1350, r); snowpuff(c, 250, 1340, t - F1 - .36, .9, 5, lit=.8); snowpuff(c, 850, 1336, t - F2 - .36, .9, 6, lit=.8)
        if t > F2 + .36: tag14(c, 880, 1262, 92, t, .8, 1.35)
    vignette(c, .5)
def s_relax(c, t, u, d):
    """Tape."""
    ok = ease(ramp(t, three.at(7), three.at(7) + .25)); j = 9 * math.sin(t * 31) * (1 - ok); hx, hy = 520 + j, 640 - j
    with Cam(c, 1.02 + .05 * ease(u / d), 540, 900):
        on_trail(c, 'late'); dim(c, .16); close(c, t, .82, 740, 790, 150, ant=(0, 0), look=(-1, -.1), lids=.42, chew=t * 7); c.save(); c.translate(668 + j, 676 - j); c.rotate(-.10 + .03 * math.sin(t * 27) * (1 - ok)); antler(c, -1, 330, .86); [(c.save(), c.translate(-20 + 6 * i, 6 + 30 * i), c.rotate(.5 - .5 * i), rr(c, -58, -17, 116, 34, 5), c.set_source_rgba(*mt('E9E3C8', .9), .92), c.fill_preserve(), c.set_source_rgba(*INK, .7), c.set_line_width(5), c.stroke(), c.restore()) for i in range(2)]; c.restore()
        bust(c, 270, 1090, 146, t, hands=((.72, -2.35), (2.15, -2.0)), bends=(-1, -1), front=(False, False), mood='shock' if ok < .5 else 'calm', look=(1, -1), halo=False)
    vignette(c, .48)
def s_sign(c, t, u, d):
    """In writing."""
    with Cam(c, 1.02 + .08 * ease(u / d), 540, 800): cross_view(c, 'late', 900); parksign(c, 540, 800, 420, .82); c.save(); c.translate(330, 1330); c.rotate(-.9); antler(c, -1, 250, .74); c.restore(); c.save(); c.translate(720, 1336); c.rotate(.95); antler(c, 1, 250, .74); c.restore(); spot(c, 540, 740, 620, .45, .5, (.01, .04, .08), .10)
    vignette(c, .5)
def s_jail(c, t, u, d):
    """He thinks it over."""
    k = out_back((t - law.at(10)) / .22, 1.8)
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 900, 0, shake(t, law.at(8) - .06, 16)): jail14(c, t, lambda c: (bust(c, 540, 960, 176, t, mood='sad', look=(0, .4), halo=False, hands=((-1.02, 1.55), (1.02, 1.55)), bends=(-1, 1)), crowned(c, 540, 960, 176, t, .95)), .9)
    if k > .05:
        with Cam(c, max(.02, k), 540, 420, rot=-.05): text(c, '6 MONTHS', 540, 450, 170, SUN, stroke=24)
    vignette(c, .5)
def s_offer(c, t, u, d):
    """Go on, says the nose."""
    n = ease(ramp(t, try_.at(2) - .1, try_.at(2) + .5)); x = 500 - 110 * n; back = 34 * ease(ramp(u, .1, 1.0))
    with Cam(c, 1.06 + .05 * ease(u / d), 520, 1080, 0, -150):
        cross_view(c, 'late', 300); c.save(); c.translate(x - 20, 1262); c.rotate(-.05 + .04 * math.sin(t * 9) * (1 - n)); c.save(); c.rotate(.22); antler(c, 1, 210, .80); c.restore(); c.save(); c.rotate(-.30); antler(c, -1, 210, .84); c.restore(); c.restore(); tag14(c, x + 96, 1226, 80, t, .85, .5); moose_side(c, 880 - 110 * n, 1268, 460, t=t, lit=.82, face=-1, ant=0, head_down=1.38, brow=1, wide=.6, look=1.0, watch=True); hero(c, 180 - back, 1266, 380, mood='scared', look=(1.1, .5), hands=((-.24, -.10 + .01 * math.sin(t * 12)), (.24, -.10)), lean=-.08)
    vignette(c, .48)
def s_try(c, t, u, d):
    """Only for a second. Nobody is looking."""
    a = try_.at(9) - .10; v = ramp(t, a, a + .20); k = 1.0 if v >= 1 else 0; b = shake(t, a + .20, 26, 6, 26); sh = ramp(t, a + .34, a + .80); pose = ease(ramp(t, a + .42, a + .62)); y = 960 + b
    with Cam(c, 1.0 + .08 * ease(u / d), 540, 900):
        on_trail(c, 'late'); dim(c, .16); block(c, t, .66, 930, 1500, 560, ant=(0, 0), wide=.9, lids=0, brow=1, look=(-1, -.2), tag=False); glow(c, 930, 1040, 420, SUN_L, .55 * ease(ramp(t, a + .30, a + 1.0))); bust(c, 500, y, 190, t, mood='calm' if v < 1 else 'smug', look=(-1.0 + 2.0 * ramp(u, .1, .45), -.3) if v < .2 else (0, -.7) if pose < .5 else (.2, 0), tilt=-.10 * pose, halo=False, hands=((-1.0, 3.2), (1.0, 3.2)) if pose < .5 else ((-1.62, 1.9), (1.62, 1.9)), bends=(1, -1))
        if v > 0: crowned(c, 500, y - 560 * (1 - v) ** 1.0, 190, t, .92, 1.0, -.10 * pose, 1.92, 1, sh)
        if v >= 1: [star_(c, x, yy, 60 * math.sin(math.pi * ramp(t, a + q, a + q + .4))) for q, x, yy in ((.34, 190, 560), (.46, 800, 540), (.60, 300, 700))]
    fl = ramp(t, FLASH - .16, FLASH); wash(c, (1, 1, .97), fl ** 2); vignette(c, .46 * (1 - fl))

# ---------------- sunrise ----------------
def dawn(c, t, u=0.0, x=-160, y=-150, up=1.0, dx=0):
    on_trail(c, 'dawn', x=x, y=y); sx, sy = 700 + x + dx, lerp(1120, 960, up) + y; rays(c, sx, sy, t * .5, .42 * up, 16); sun_(c, sx, sy, 74, t, up)
def s_wake(c, t, u, d):
    """He slept standing up, like they do."""
    up = ease(ramp(t, sun.at(1) - .5, sun.at(4) + .1)); wake = ramp(t, sun.at(2) - .06, sun.at(2) + .06); r = 178; y = 960 + 5 * math.sin(t * 2.2)
    with Cam(c, 1.0 + .07 * ease(u / d), 540, 900):
        dawn(c, t, up=up, dx=-290); wash(c, (.20, .10, .30), .34 * (1 - up)); g = up; bust(c, 560, y, r, t, mood='happy' if t > sun.at(4) - .1 else 'calm', blink=1 if wake < .5 or .5 < u - (sun.at(2) - FLASH) < .6 else 0, look=(-.9, -.2), tilt=.05 * (1 - wake), halo=False); crowned(c, 560, y, r, t, 1.0, 1.0, .05 * (1 - wake), 1.92)
        if wake < .5: [text(c, 'Z', 560 + 24 * i + 14 * math.sin(t * 2 + i), 640 - 84 * i - 30 * ((t * .6) % 1), 76 + 20 * i, PAPER, stroke=11) for i in range(3)]
        lgrad(c, 0, 1300, 1080, 600, ((0, rgb('FFF0B8'), .38 * up), (.6, rgb('FFD98A'), .05), (1, rgb('FFD98A'), 0))); c.paint()
    wash(c, (1, 1, .97), 1 - ease(ramp(u, 0, .42))); vignette(c, .28)
def s_sunrise(c, t, u, d):
    """He made it."""
    j = 74 * abs(math.sin((t - sun.at(5)) * 7.4)) if t > sun.at(5) - .02 else 0; f = ((-.10, 0), (.10, 0)) if j < 10 else ((-.15, -.05), (.15, -.03))
    with Cam(c, punch(u, .06), 540, 1000): dawn(c, t, dx=-250); soft(c, 540, 1296, 200 - j, 26, (.35, .2, .45), .35); r = hero(c, 540, 1290 - j, 680, feet=f, hands=((-.27, -.25), (.27, -.25)), mood='happy'); crowned(c, r['head'][0], r['head'][1], r['r'], t, 1.0, 1.0, .06 * math.sin(t * 15), 1.9)
    vignette(c, .26)
def s_gone(c, t, u, d):
    """The trail is free."""
    k = ease(u / d)
    with Cam(c, 1.0 + .05 * k, 540, 1000):
        dawn(c, t); a = 1 - ramp(u, .05, .8); c.push_group(); block(c, t, 1.0, ant=(0, 0), tag=False, watch=False); g = c.pop_group(); c.set_source_rgba(1, 1, .92, .85 * a); c.mask(g); R = random.Random(8); [star_(c, 540 + R.uniform(-190, 190), 1290 - R.uniform(0, 700) - 90 * u, 34 * math.sin(math.pi * clamp((u - R.uniform(0, .5)) / .6))) for _ in range(16)]
    from_behind(c, 540, 1590, 190, t, 'him', 1.0, tilt=.10 * math.sin(u * 5), ants=.95); vignette(c, .28)
def s_guy(c, t, u, d):
    """Crack."""
    a = sun.at(17) - .02; k = ease(ramp(t, a, a + .5)); cr = sun.at(19) - .02; q = t - cr
    with Cam(c, 1.0 + .07 * ease(u / d), 540, 900, 0, shake(t, cr, 9, 9)):
        dawn(c, t, y=-190); guy91(c, 520 + 10 * k, 760, 168, t, hands=((lerp(-1.2, -1.9, k), lerp(3.4, -1.25, k)), (lerp(1.3, 2.0, k), lerp(3.4, -1.05, k))), bends=(1, -1), lean=.45 * k, tilt=-.14 * k, squint=1 if k > .3 else 0, happy=.8 * k, lids=.3, watch=1)
        if 0 < q < .4: [line(c, [(760 + 70 * math.cos(b), 1120 + 70 * math.sin(b)), (760 + 150 * math.cos(b), 1120 + 150 * math.sin(b))], 15, INK, 1 - q / .4) for b in (-.9, -.3, .3, .9)]
    vignette(c, .28)
def s_thanks(c, t, u, d):
    """He looks at his watch. It has said twelve since 1991."""
    a = guy.at(2) - .10; k = ease(ramp(t, a, a + .24)); on = 1 if (t * 1.6) % 1 < .74 else 0; tk = talk_amt(guy, t)
    with Cam(c, 1.0 + .08 * ease(u / d), 540, 840): dawn(c, t, y=-260); guy91(c, 520, 800, 196, t, hands=((-1.25, 3.3), (lerp(1.85, .92, k), lerp(-.55, 2.15, k))), bends=(1, -1), talk=tk, look=(lerp(.2, .5, k), lerp(0, .9, k) if t < guy.at(4) else 0), happy=.7 if t < a or t > guy.t1 else 0, wide=1 if t > guy.at(4) else 0, lids=.2, watch=1, wlab='12:00' if on else '')
    vignette(c, .28)
def ear_(c, x, y, s, k, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * k, s * k); path(c, ('M', -.20, .10), ('C', -.34, -.26, -.24, -.70, .02, -.98), ('C', .24, -.70, .32, -.28, .20, .10), 'Z'); fill_stroke(c, rgb(FUR14), .10); path(c, ('M', -.08, .02), ('C', -.16, -.26, -.10, -.54, .02, -.74), ('C', .13, -.52, .17, -.26, .10, .02), 'Z'); fillc(c, 'D9A58A'); c.restore()
def s_hoof(c, t, u, d):
    """Bye. By the way."""
    b = hoof.at(3) - .04; k = ease(ramp(t, b, b + .30)); z = lerp(1.92, 1.0, k); w = math.sin(t * 13) * (1 - ramp(t, b + .1, b + .35)); r = 176; x, y = 470, 1010; see = t > b + .18; q = t - POOF; er = out_back(ramp(t, hoof.at(5) + .22, hoof.at(5) + .40), 2)
    with Cam(c, z, 470, lerp(1240, 900, k), lerp(20, 0, k), lerp(20, 0, k)):
        dawn(c, t); m = ramp(u, 0, d); gx, gs = 700, lerp(250, 170, m); from_behind(c, gx, 1010 - 40 * m, gs * .20, t, 'him', 1.0, pack=True) if False else None
        if q < .10:
            if er > .05: [ear_(c, x + s_ * r * .96, y - r * .18, r * .95, er, s_ * 1.05) for s_ in (-1, 1)]
            bust(c, x, y, r, t, hands=((-1.0, 3.2), None), mood='happy' if not see else 'shock', look=(1.3, -1.3) if see else (0, 0), halo=False); crowned(c, x, y, r, t, 1.0, 1.0, 0, 1.9); hoof_arm(c, (x + r * .82, y + r * 1.75), (x + r * (2.05 + .22 * w), y - r * (.62 + .05 * abs(w))), r, -1)
        else: close(c, t, 1.0, x + 20, y - 90, 150, him=1, tash=0, wide=1, lids=0, brow=.9, watch=False, tilt=.03 * math.sin(t * 30) * (1 - ramp(q, .2, .5)), look=(0, 0), steam=.4)
        if -.06 < q < .75: [puff(c, x + 40 + math.cos(i * .7) * (90 + 330 * out_cubic((q + .06) / .5)) * (.7 + .3 * math.sin(i * 3)), y - 40 + math.sin(i * .7) * (110 + 360 * out_cubic((q + .06) / .5)) * (.7 + .3 * math.cos(i * 2)), 190 * (1 - ramp(q, .16, .75)) + 30, (1, 1, 1), 1 - ramp(q, .20, .75)) for i in range(20)]
    vignette(c, .28)
def s_next(c, t, u, d):
    """The same picture, one place further."""
    k = ease(ramp(t, DAY, end.t0 - .06)); lit = lerp(1.0, .88, k); up = out_back(ramp(t, end.t0 - .22, end.t0 + .14), 1.2); q = t - end.t1; bl = 1 if .10 < q < .20 or .62 < q < .70 else 0
    with Cam(c, 1.0 + .03 * ramp(t, end.t0, TOTAL), 540, 1000):
        on_trail(c, 'dawn', 'dusk', k)
        if 0 < k < 1: v = ramp(t, DAY, end.t0 - .06); sun_(c, lerp(540, 1180, v), 860 - 520 * math.sin(math.pi * lerp(.10, .92, v)), 60, t, 1 - .5 * v)
        block(c, t, lit, him=1, tash=0, wide=1, lids=0, brow=.9, watch=False, look=(0, .5), blink=bl, mouth=.55 * math.sin(math.pi * ramp(q, .26, .60)) if q > .26 else 0, steam=.9)
        if q > .26: v = ramp(q, .26, .40); c.push_group(); text(c, 'MOO?', 760, 800 - 40 * ramp(q, .26, 1.1), 104 * max(.02, out_back(v, 2)), PAPER, stroke=16); c.pop_group_to_source(); c.paint_with_alpha(1 - ramp(q, .95, 1.12))
    from_behind(c, 540, lerp(2150, 1576, up), 190, t, 'her', .97, tilt=-.05 * ease(ramp(t, end.at(2), end.at(3))), talk=1 if end.t0 < t < end.t1 else 0); vignette(c, .28 + .14 * k)

SHOTS = [(0, s_block), (hook.at(6) - .10, s_ants), (call.t0 - .08, s_dusk), (call.at(2) - .10, s_car), (call.at(8) - .06, s_deep), (call.at(16) - .10, s_rule), (wait.t0 - .10, s_still), (title.t0 - .06, s_title),
         (signs.t0 - .08, s_ears), (signs.at(4) - .10, s_hump), (signs.at(11) - .06, s_lick), (signs.at(16) - .10, s_hungry), (signs.at(19) - .08, s_charge), (q1.t0 - .06, s_ab), (a1.at(1) - .10, s_board), (a1.at(14) - .12, s_chase),
         (tree.t0 - .06, s_round), (tree.at(11) - .12, s_evening), (mid.t0 - .08, s_watch), (mid.at(7) - .16, s_think), (three.t0 - .08, s_drop), (three.at(6) - .06, s_relax), (law.t0 - .08, s_sign), (law.at(8) - .08, s_jail), (try_.t0 - .08, s_offer), (try_.at(5) - .10, s_try),
         (FLASH, s_wake), (sun.at(5) - .08, s_sunrise), (sun.at(8) - .08, s_gone), (sun.at(13) - .10, s_guy), (guy.t0 - .06, s_thanks), (hoof.t0 - .08, s_hoof), (DAY, s_next)]
STARTS = [a for a, _ in SHOTS] + [TOTAL]

def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); SUNNY[0] = 1.0 if t >= FLASH else 0.0
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore()
    if f is s_next: v = ramp(t, DAY, end.t0 - .06); night_clock(c, 1916 + 538 * ease(v), M0, M1, 1.0) if v < 1 else night_clock(c, 1014, M0, M1, 1.0)      # a new night, and somebody else
    elif f is not s_title: night_clock(c, minute(t), M0, M1, 1.0, math.exp(-((t - FLASH - .2) * 2.2) ** 2) * 1.6 if t > FLASH - .3 else 0)
    draw_caption(c, CH, t, CAP_Y, hide=('title',))

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/ep14_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
