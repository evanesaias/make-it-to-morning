"""Episode 21: turn around. Rain, a road that ends in black water, and a calm voice in the car that always sees the water first. He takes it for the GPS, and so does everybody else. The light for the passenger's seat belt will not go off, so at 3 AM he buckles in the empty seat. The voice says thank you.
The car has no GPS. It was cheap, it smells like a lake, and there is a line of dried mud around its doors: it has been under water, with her in it. "How did you know when to turn around?" "Because one night, I didn't." Then the belt goes slack, the little light comes on, and the first line of the video finishes the sentence: turn around.
It is in the picture from the start: no screen on the dashboard in any shot, the radio is off, the window next to the empty seat fogs up, the voice always comes from the right."""
import sys
from assets_flood import *
from assets_cave import soundword

PLAN = [('turn1', .10, .10), ('hook', .05, .24), ('call', .05, .38), ('title', .05, .42), ('foot', .05, .16), ('turn2', .05, .14), ('gone', .05, .22), ('half', .05, .34), ('stop', .05, .16), ('hill', .05, .26), ('ding', .05, .62), ('thanks', .05, 1.32), ('gps', .05, .34), ('stare', .05, .62), ('sun', .05, .85), ('end', .05, 1.42)]
L, TOTAL = timeline('ep21', PLAN); SAY['voice'] = rgb('7FE3FF')
CH = caption_chunks(L)
turn1, hook, call, title, foot, turn2, gone, half, stop, hill, ding, thanks, gps, stare, sun, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and ch['t0'] > hook.at(14) - .10: ch['col'] = EMBER
CH = [ch for ch in CH if ch['key'] != 'title']
CLICK = ding.words[16][2] + .20           # the light goes out
SLACK = end.t1 + .34                      # she is gone
RED = end.t1 + .92                        # and the light is back
M0, M1 = 1420, 1885      # 11:40 PM; 7:25 AM, sunrise near Richmond, Virginia, on Jan 2
CLOCK = clock([(0, 1420), (call.t1, 1421), (foot.t0, 1424), (foot.t1, 1426), (turn2.t0, 1441), (half.t1, 1449), (stop.t0, 1462), (hill.t1, 1466), (ding.at(4) - .1, 1478), (ding.at(6) - .02, 1612), (ding.at(6) + .2, 1620), (thanks.t1, 1621), (gps.t1, 1622), (stare.at(2), 1624), (sun.t0 - .06, 1883), (sun.t0 + .1, 1885), (TOTAL, 1889)])
PERL = PER21                              # the light blinks in time with the wipers
def lamp(t):
    """The little light. Off once the empty seat is buckled in, and back on at the very end."""
    if CLICK <= t < RED: return 0.0
    if t >= RED: return 1.0
    return 1.0 if t % PERL < .58 else .10
def sm(t, sp, ph=0.0): return math.sin(t * sp + ph)
def driver21(t, mood='calm', look=(0, 0), hands=((-.98, 1.86), (.98, 1.86)), **f):
    f.setdefault('halo', False)
    return lambda c, x, y, r: bust(c, x, y, r, t, hands=hands, mood=mood, look=look, **f)

# ---------------- 11:40 PM ----------------
def pov21(c, t, shore=930, tod='night', z=1.0, sign=True, rain=1.0, lights=1.0, puddle=False, wipe=True, lamp_=None, fog=0.0, eyes=(0, .2), mood='scared', turn=0.0, dx=0.0, flash=0.0, level=None, tadd=0.0):
    """What he sees."""
    c.save(); c.translate(VX21, VY21); c.scale(z, z); c.translate(-VX21 + dx, -VY21); bgroad21(c, tod); (headlight21(c, t, 1010, lights) if lights > .02 else None)
    if puddle: puddle21(c, t, 905, tod)
    else: flooded21(c, t, shore, tod, lights, ring=rain)
    if sign and not puddle: drowned21(c, t, tod=tod)
    if rain > .02: rain21(c, t, .9 * rain)
    c.restore(); lightning21(c, flash); hood21(c, .55 if tod == 'night' else .95); drops21(c, t, 1.0, wipe, max(.35, rain)); wipers21(c, t if wipe else 0, on=wipe); cockpit21(c, t, lamp(t) if lamp_ is None else lamp_, .5 if tod == 'night' else .9, True, turn, None, fog, eyes, mood)
def s_road(c, t, u, d):
    """The first thing one sees: where the road goes."""
    pov21(c, t, 935, z=1.0 + .13 * out_cubic(u / d), eyes=(.2, .3), mood='shock'); vignette(c, .42)
def s_brake(c, t, u, d):
    """Just."""
    a = hook.at(2) - START['s_brake']; k = out_cubic(clamp(u / .85)); x = lerp(-420, 296, k); nose = .035 * math.sin(math.pi * clamp((u - .10) / .85)) * (u < .95)
    with Cam(c, 1.0 + .07 * ease(u / d), 560, 1000, 0, -70): bacross21(c, 'night', -60, 0); shoreside21(c, t, 706); [line(c, [(x - 360 - 300 * (1 - k), y), (x - 260, y)], 15, rgb('0A1018'), .7) for y in (1186, 1194)]; car21(c, x, 1190, 720, t, .8, 1.0, 1, dict(mood='shock', look=(1, .1), halo=False), tilt=nose, brake=1.0, roll=x / 60); [puff(c, x - 260 - 30 * i - 60 * u, 1176 - 12 * (i % 3), 18 + 40 * clamp(u / .8), (.75, .88, .92), .35 * (1 - clamp(u / .9))) for i in range(7)]; rain21(c, t, .9)
    vignette(c, .40)
def s_saw(c, t, u, d):
    """Who said that? The dashboard, of course."""
    a = hook.at(11) - START['s_saw']; lk = ease(ramp(u, a - .1, a + .15))
    with Cam(c, lerp(1.20, 1.28, ease(u / d)), 560, 900): cabin21(c, t, driver21(t, 'scared' if lk < .5 else 'calm', (lerp(0, -.55, lk), lerp(-.1, .75, lk))), lamp=lamp(t), fog=.35 + .35 * sm(t, 1.7)); rain21(c, t, .45, (0, 1))
    vignette(c, .46)
def s_dontask(c, t, u, d):
    """A light. A radio, switched off. That is all there is."""
    with Cam(c, lerp(1.0, 1.24, ease(u / d)), 700, 780): dash21(c, t, lamp(t))
    vignette(c, .56)
def s_time(c, t, u, d):
    """One car, one road."""
    with Cam(c, lerp(1.10, 1.0, ease(u / d)), 540, 960): crossing21(c, t, 60); cartop21(c, 650, 1010, 330, 0); rain21(c, t, .7, (0, 1))
    vignette(c, .50)
def s_lot(c, t, u, d):
    """Yesterday. No questions, please."""
    a, b = call.at(4) - START['s_lot'], call.at(8) - START['s_lot']; p = 0 if u < a else (1 + clamp((u - a) / .5) * .99 if u < b else 2 + clamp((u - b) / .5)); hp = out_back(ramp(u, b + .10, b + .32), 1.5)
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 920): lot21(c, t, p, 1.0)
    if hp > .02: bust(c, 896, lerp(1500, 1140, hp) - 26 * abs(sm(t, 8)) * (hp > .9), 128, t, hands=((-1.0, 3.2), (.95, -.55 + .1 * sm(t, 16))), bends=(1, -1), mood='happy', halo=False); x, y = 896 + .98 * 128, lerp(1500, 1140, hp) - 26 * abs(sm(t, 8)) * (hp > .9) - .98 * 128; c.save(); c.translate(x, y); c.rotate(.2 * sm(t, 16)); c.new_path(); c.arc(0, 0, 26, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgb(*rgb('FFD24A')); c.set_line_width(9); c.stroke(); line(c, [(0, 26), (6, 84)], 26, INK); line(c, [(0, 26), (6, 84)], 12, rgb('DCE3EE')); line(c, [(6, 70), (24, 68)], 22, INK); line(c, [(6, 70), (24, 68)], 9, rgb('DCE3EE')); c.restore()
    vignette(c, .22)
def s_glove(c, t, u, d):
    """It came with a frog."""
    a = call.at(11) - START['s_glove']
    with Cam(c, 1.0 + .07 * ease(u / d), 540, 800): glove21(c, t, out_back(ramp(u, a - .16, a + .12), 1.3))
    vignette(c, .42)
def s_lamp(c, t, u, d):
    """Ding."""
    k = ease(ramp(t, call.at(20), call.at(23))); v = lamp(t)
    with Cam(c, lerp(1.05, 1.95, k), lerp(600, 742, k), lerp(800, 700, k), lerp(0, -202, k)): dash21(c, t, v)
    vignette(c, .52)
def s_nobody(c, t, u, d):
    """Look at the window."""
    f = ease(ramp(u, .75, 1.45)) * (1 - .35 * ramp(u, 1.5, d + .3))
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 520, 800): seat21(c, t, .70, belt=0, fog=f); soft(c, 300, 1250, 700, 420, LAMPR, .12 * lamp(t))
    vignette(c, .48)
def s_title(c, t, u, d):
    """The wipers bring it."""
    th = theta21(t); pov21(c, t, 935, z=1.10, eyes=(0, -.3), mood='shock'); wash(c, (.01, .03, .06), .38); title_words(c, u, 760); vignette(c, .50)

# ---------------- one foot ----------------
def s_deep(c, t, u, d):
    """Flat, quiet, a bit shiny."""
    with Cam(c, 1.30 + .10 * ease(u / d), 600, 800): bgroad21(c); headlight21(c, t); flooded21(c, t, 935); drowned21(c, t, lit=.82); rain21(c, t, .8)
    vignette(c, .40)
def s_tell(c, t, u, d):
    """That sign is on a post, and the post is taller than he is."""
    k = ease(ramp(u, .02, .55)); r = ease(ramp(u, .22, 1.05))
    with Cam(c, 1.0 + .06 * k, 560, 1000, 0, lerp(0, -250, k)): cutroad21(c, t); car21(c, 140, 992, 500, t, .85, driver=dict(mood='shock' if u > .7 else 'calm', look=(1, .5), halo=False)); depth21(c, 566, 1010, 1478, 7, r); rain21(c, t, .45, (0,))
    vignette(c, .36)
def s_foot(c, t, u, d):
    """Page twelve."""
    a, b = foot.at(11) - START['s_foot'], foot.at(17) - START['s_foot']
    with Cam(c, 1.04 + .04 * ease(u / d), 540, 760): poster21(c, t, u, ease(ramp(u, a - .1, a + .9)), ramp(u, b, b + 1.1), out_back(ramp(u, a - .06, a + .16), 1.7))
    vignette(c, .20)
def arc21(k):
    """The turn, seen from above: up on the right side of the road, around, and down on the left."""
    if k < .25: return 650, lerp(1240, 960, k / .25), 0.0
    if k < .75: a = math.pi * (k - .25) / .5; return 540 + 110 * math.cos(a), 960 - 128 * math.sin(a), -a
    return 430, lerp(960, 1420, (k - .75) / .25), -math.pi
def s_uturn(c, t, u, d):
    """Turn around. That is the whole trick."""
    k = ease(clamp(u / (d * .98)))
    with Cam(c, 1.10, 540, 980): crossing21(c, t, 60); P = [arc21(k * i / 40)[:2] for i in range(41)]; [line(c, [(x + dx, y) for x, y in P], 12, rgb('141C24'), .6) for dx in (-46, 46)]; x, y, r = arc21(k); cartop21(c, x, y, 330, r); rain21(c, t, .7, (0, 1))
    vignette(c, .44)
def s_turn2(c, t, u, d):
    """Again? For that?"""
    pov21(c, t, puddle=True, z=1.0 + .10 * out_cubic(u / d), eyes=(.1, .7), mood='cross'); vignette(c, .42)
def s_puddle(c, t, u, d):
    """One picture, from the top down."""
    a = gone.at(6) - START['s_puddle']; k = ease(ramp(u, a - .06, a + .95))
    with Cam(c, lerp(1.24, .96, k), 580, 900, 0, lerp(60, -560, k)): cutroad21(c, t, 'hole'); car21(c, 82, 990, 500, t, .85, driver=dict(mood='calm' if k < .3 else 'shock', look=(1, .4), halo=False)); (duck21(c, 610 + 14 * sm(t, 1.4), 984 + 2 * sm(t, 5), 44)); rain21(c, t, .45 * (1 - k), (0,)) if k < 1 else None
    vignette(c, .40)
def duck21(c, x, y, s): path(c, ('M', x - s, y - s * .10), ('C', x - s * .9, y + s * .30, x + s * .8, y + s * .30, x + s * .9, y - s * .30), ('C', x + s * .5, y - s * .24, x + s * .2, y - s * .3, x, y - s * .36), ('C', x - s * .4, y - s * .4, x - s * .8, y - s * .40, x - s, y - s * .10), 'Z'); fill_stroke(c, rgb('FFD84D'), s * .13); c.new_path(); c.arc(x - s * .36, y - s * .66, s * .42, 0, 2 * math.pi); fill_stroke(c, rgb('FFD84D'), s * .13); poly(c, [(x - s * .74, y - s * .72), (x - s * 1.16, y - s * .56), (x - s * .72, y - s * .48)]); fill_stroke(c, EMBER, s * .10); c.new_path(); c.arc(x - s * .46, y - s * .74, s * .07, 0, 2 * math.pi); fillc(c, INK)
def s_half(c, t, u, d):
    """Ten cars came to the water."""
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 860): eyesoff21(c, t, ease(ramp(t, half.at(5) - .1, half.at(11) + .25))); rain21(c, t, .45, (0, 1))
    k = out_back(ramp(t, half.at(0) - .02, half.at(0) + .22), 1.5)
    if k > .03:
        with Cam(c, k, 540, 450): text(c, 'MORE THAN HALF', 540, 486, 122, rgb('FF6A5A'), stroke=17)
    vignette(c, .46)

# ---------------- stop here ----------------
def s_stop(c, t, u, d):
    """He is getting used to it."""
    with Cam(c, lerp(1.24, 1.30, ease(u / d)), 560, 900): cabin21(c, t, driver21(t, 'calm', (-.5, .5)), lamp=lamp(t), fog=.45 + .30 * sm(t, 1.7)); rain21(c, t, .45, (0, 1))
    vignette(c, .46)
def s_hill(c, t, u, d):
    """The only dry place for miles."""
    a = hill.at(6) - START['s_hill']; f = (1 if a - .02 < u < a + .05 or a + .12 < u < a + .16 else .35 * (1 - clamp((u - a - .16) / .4)) if u > a + .16 else 0)
    with Cam(c, lerp(1.18, 1.0, ease(u / d)), 540, 840): hill21(c, t, 'night', 0, lights=.35, driver=dict(mood='happy', halo=False)); (bolt21(c, 236, 330, 400, 3, 1.0 if u < a + .22 else 1 - clamp((u - a - .22) / .2)) if a - .02 < u < a + .42 else None); rain21(c, t, .75, (0, 1))
    lightning21(c, .42 * f); vignette(c, .38)
def s_pat(c, t, u, d):
    """Good radio."""
    p = 26 * abs(sm(u, 10.5)); hx, hy = lerp(1240, 800, ease(clamp(u / .22))), 1010 - p
    with Cam(c, 1.06 + .05 * ease(u / d), 640, 960): dash21(c, t, lamp(t)); sleeve(c, (1330, 1500), (hx, hy), 210, -1, mt(TEAL, .75), mt(EMBER, .75))
    vignette(c, .48)
def s_sleep(c, t, u, d):
    """One eye."""
    v = lamp(t); op = v > .5 and u > .55
    with Cam(c, lerp(1.34, 1.46, ease(u / d)), 640, 880): cabin21(c, t, lambda c, x, y, r: (bust(c, x, y, r, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='cross' if op else 'tired', look=(-.6, .6), blink=0 if op else 1, tilt=.12, halo=False)), lamp=v, fog=.4 + .35 * sm(t, 1.7), wipe=False); rain21(c, t, .45, (0, 1)); wash(c, LAMPR, .10 * v)
    vignette(c, .52)
def s_tape(c, t, u, d):
    """Tape. More tape. His cap."""
    v = lamp(t); n = d / 3; i = min(2, int(u / n)); q = u - i * n; z = 1 + .12 * (1 - out_cubic(q / .2))
    with Cam(c, 1.72 * z, 742, 672): dash21(c, t, v)
    with Cam(c, 1.72 * z, 742, 672):
        if i == 0: tapex21(c, 742, 660, 330)
        elif i == 1: [rrect_(c, 560, 512 + 66 * j, 370, 58, 5, mt('D9C48A', .8 - .06 * (j % 2)), 9, mink(.7)) for j in range(5)]
        else: c.save(); c.translate(742, 800); cap(c, 205, 22); c.restore()
        if v > .5: glow(c, 742, 660, 420, LAMPR, .62 if i < 2 else .5)
        if i == 2 and v > .5: [line(c, [(742 + math.cos(a) * 270, 660 + math.sin(a) * 250), (742 + math.cos(a) * 330, 660 + math.sin(a) * 310)], 13, LAMPR, .9) for a in [j * .5236 for j in range(12)]]
    vignette(c, .52)
def s_enough(c, t, u, d):
    """That is it."""
    v = lamp(t); a = ding.at(8) - START['s_enough']; k = u > a - .05
    with Cam(c, lerp(1.0, 1.12, ease(u / d)) + (.04 * math.exp(-(u - a) * 8) if k else 0), 540, 800, 5 * sm(t, 47) * k): c.set_source_rgb(*rgb('0E1A24')); c.paint(); soft(c, 540, 700, 800, 900, rgb('1E3A48'), .8); [drip21(c, R_.uniform(0, W), R_.uniform(280, 1300), R_.uniform(4, 13), .5) for R_ in [random.Random(4)] for _ in range(90)]; bust(c, 540, 830, 236, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='tired' if not k else 'cross', look=(-.8, .7) if k else (0, .2), halo=False, blink=0); soft(c, 130, 1300, 700, 700, LAMPR, .50 * v)
    wash(c, LAMPR, .06 * v); vignette(c, .50)
def s_buckle(c, t, u, d):
    """Click."""
    a = CLICK - START['s_buckle']; k = ease(clamp(u / (a * .72))) * .55 + .45 * ease(ramp(u, a - .16, a)); sh = shake(u, a, 14, 11, 60)
    with Cam(c, 1.0 + .10 * ease(u / d), 530, 860, 0, sh): buckle21(c, t, k); y = lerp(-250, 0, k); sleeve(c, (-200, 300), (330, 560 + y), 230, 1, mt(TEAL, .8), mt(EMBER, .8)) if u < a + .3 else None
    if u > a: q = u - a; [line(c, [(530 + math.cos(b) * 300, 830 + math.sin(b) * 300), (530 + math.cos(b) * (360 + 300 * q), 830 + math.sin(b) * (360 + 300 * q))], 16, PAPER, 1 - clamp(q / .22)) for b in [i * .5236 for i in range(12)]]; soundword(c, 'CLICK', 540, 420, 190, PAPER, q, .8, 0, -10, -.05, .2)
    wash(c, LAMPR, .07 * lamp(t)); vignette(c, .46)

# ---------------- thank you ----------------
def s_quiet(c, t, u, d):
    """Peace, for one second."""
    a = thanks.words[1][2] - START['s_quiet'] - .22; s_ = u > a; j = 22 * math.exp(-(u - a) * 9) * math.cos((u - a) * 34) if s_ else 0
    with Cam(c, lerp(1.22, 1.30, ease(u / d)), 580, 900, 0, 0): cabin21(c, t, lambda c, x, y, r: bust(c, x, y - j, r, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='shock' if s_ else 'happy', look=(0, 0) if u < a + .3 else (-1.2, .1), halo=False, tilt=0 if s_ else .06), lamp=0, belt=1.0, fog=.30, wipe=False); rain21(c, t, .45, (0, 1))
    vignette(c, .48)
def s_belted(c, t, u, d):
    """It is around somebody."""
    with Cam(c, lerp(1.0, 1.12, ease(u / d)), 600, 900): seat21(c, t, .70, 1.0, 1.0, fog=.55 + .45 * sm(u, 4.2, -.6), wet=.35)
    vignette(c, .52)
def s_remember(c, t, u, d):
    """Something about this car."""
    with Cam(c, lerp(1.10, 1.30, ease(u / d)), 540, 800): c.set_source_rgb(*rgb('0E1A24')); c.paint(); soft(c, 540, 700, 800, 900, rgb('1E3A48'), .8); [drip21(c, R_.uniform(0, W), R_.uniform(280, 1300), R_.uniform(4, 13), .5) for R_ in [random.Random(4)] for _ in range(90)]; bust(c, 540, 830, 236, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='shock', look=(0, 0) if u < .8 else (.1, .9), halo=False, shiver=.5); oval(c, 330, 800 + 60 * ((u * 1.1) % 1), 14, 21); fill_stroke(c, rgb('9FE4FF'), 6)
    vignette(c, .54)
def s_nogps(c, t, u, d):
    """Radio. Speedometer. A light. Nothing else, in any picture."""
    a = gps.at(10) - START['s_nogps']; k = out_back(ramp(u, a - .62, a - .38), 1.5); X = lerp(60, -30, ease(u / d)); n = ramp(u, a + .10, a + .34)
    with Cam(c, .84, 540, 1000, X):
        dash21(c, t, 0.0)
        if k > .03:
            with Cam(c, k, 560, 420): c.save(); c.set_dash([34, 22], -t * 40); rr(c, 335, 172, 450, 250, 40); c.set_source_rgb(*rgb('7FE3FF')); c.set_line_width(13); c.stroke(); c.restore(); line(c, [(560, 424), (560, 470)], 30, rgb('7FE3FF'), .5); text(c, 'GPS', 560, 342, 140, rgb('7FE3FF'))
            if n > .01: z = out_back(n, 1.7); c.save(); c.translate(700, 432); c.rotate(-.07); c.scale(z, z); rrect_(c, -256, -50, 512, 100, 20, SUN_L, 15, INK); text(c, 'NOT INCLUDED', 0, 23, 64, INK); c.restore()
    vignette(c, .52)
def s_stare(c, t, u, d):
    """Four hours and twenty minutes of it."""
    k = ease(ramp(t, stare.at(2), sun.t0 - .10)); br = .5 + .5 * sm(u, 5.4); hm = driver21(t, 'shock', (0, -.05), shiver=.35, spark=None)
    with Cam(c, lerp(1.14, 1.20, ease(u / d)), 560, 900):
        cabin21(c, t, hm, lamp=0, belt=1.0, fog=.25 + .65 * br, wipe=False, rainy=1 - .5 * k)
        if k > .02: SUNNY[0] = k; c.push_group(); cabin21(c, t, hm, .95, 0, 1.0, .20 + .55 * br, 'dawn', False, .5); c.pop_group_to_source(); c.paint_with_alpha(k); SUNNY[0] = 0.0
        if k < .8: rain21(c, t, .45 * (1 - k), (0, 1))
    vignette(c, lerp(.48, .24, k))

# ---------------- 7:25 AM ----------------
def s_sunup(c, t, u, d):
    """What had been standing there all the time."""
    r = 1 - ramp(t, sun.at(3) - .1, sun.at(3) + .5); lv = ease(ramp(t, sun.at(4) - .15, sun.at(7) + .30)); shore = lerp(950, 772, lv); z = lerp(1.0, 1.62, ease(ramp(t, sun.at(4), sun.at(8) - .1))); wl = lerp(588, 884, lv)
    with Cam(c, z, 800, 700, lerp(0, -190, (z - 1) / .62), lerp(0, 90, (z - 1) / .62)):
        bgroad21(c, 'dawn'); sun_(c, 500, 640, 56, t, 1.0); [soft(c, 200 + 220 * i + 20 * sm(t, .8, i), 716, 200, 26, (1, .95, .90), .55) for i in range(4)]; flooded21(c, t, shore, 'dawn', 0, ring=r)
        if lv > .05: [soft(c, x, y, a, a * .12, rgb('8A98B8'), .55 * lv) for x, y, a in ((420, 930, 110), (640, 1060, 150), (300, 1120, 150))]
        c.save(); c.rectangle(500, 300, 700, wl - 300); c.clip(); tadd21(c, 800, 708, 212, 1.0, .10, .42, 1.0); c.restore()
        if 0 < lv < .97: line(c, [(676, wl), (930, wl + 2)], 6, (1, 1, 1), .7); ripples(c, 802, wl + 4, t, 170, 2, .12, .7, 1.2, (1, 1, 1))
        if r > .02: rain21(c, t, .6 * r, (0, 1))
    vignette(c, .20)
def s_made(c, t, u, d):
    with Cam(c, 1.10 + .05 * ease(u / d), 540, 840): hill21(c, t, 'dawn', 0, lights=0, inside_=0, level=1.0, driver=dict(mood='happy', halo=False)); c.save(); c.rectangle(-300, -300, W + 600, 1190); c.clip(); rays(c, 540, 760, t * .5, .20, 18); c.restore()
    vignette(c, .20)
def s_ask(c, t, u, d):
    """He turns his head. Slowly."""
    a = sun.at(14) - START['s_ask']; k = ease(ramp(u, a - .3, a + .3)); tk = .7 * abs(sm(t, 13)) if t > sun.at(15) else 0
    with Cam(c, lerp(1.16, 1.24, ease(u / d)), 560, 900): cabin21(c, t, driver21(t, 'scared' if k < .5 else 'calm', (lerp(.1, -1.2, k), 0), hands=((-1.0, 3.2), (1.0, 3.2)), talk=tk), .95, 0, 1.0, .35 + .35 * sm(t, 1.9), 'dawn', False, .4)
    vignette(c, .26)
def s_how(c, t, u, d):
    """And waits."""
    tk = .7 * abs(sm(t, 13)) if t < sun.t1 else 0
    with Cam(c, lerp(1.06, 1.20, ease(u / d)), 500, 800): c.set_source_rgb(*rgb('B9A6C4')); c.paint(); lgrad(c, 0, 250, 0, 1300, ((0, '7E94D0', 1), (.6, 'E8B4B4', 1), (1, 'FFDCAE', 1))); c.paint(); soft(c, 160, 760, 620, 620, (1, .93, .72), .75); [drip21(c, R_.uniform(0, W), R_.uniform(280, 1300), R_.uniform(4, 13), .6) for R_ in [random.Random(4)] for _ in range(60)]; bust(c, 600, 830, 236, t, hands=((-1.0, 3.2), (1.0, 3.2)), mood='sad' if t > sun.t1 + .2 else 'calm', look=(-1.25, .0), talk=tk, halo=False, blink=1 if .30 < t - sun.t1 < .40 else 0)
    vignette(c, .26)
def s_end(c, t, u, d):
    """She did not. Then the belt has nobody to hold."""
    b = 1 - ease(ramp(t, SLACK, SLACK + .30)); red = 1.0 if t >= RED else 0.0; f = (.55 + .30 * sm(u, 3.4)) * b
    with Cam(c, lerp(1.0, 1.12, ease(clamp(u / (d - .5)))), 580, 880): seat21(c, t, .96, 1.0, b, fog=f, tod='dawn', wet=.9, breathe=b, rainy=0, light=.8, drip=1.0)
    if red: soft(c, 300, 1500, 900, 700, LAMPR, .60); wash(c, LAMPR, .06)
    vignette(c, .30 + .10 * red)

SHOTS = [(0, s_road), (hook.at(0) - .06, s_brake), (hook.at(5) - .06, s_saw), (hook.at(14) - .06, s_dontask), (call.t0 - .06, s_time), (call.at(2) - .08, s_lot), (call.at(10) - .08, s_glove), (call.at(15) - .06, s_lamp), (call.at(25) - .10, s_nobody), (title.t0 - .06, s_title),
         (foot.t0 - .06, s_deep), (foot.at(4) - .10, s_tell), (foot.at(10) - .08, s_foot), (foot.at(21) - .10, s_uturn), (turn2.t0 - .06, s_turn2), (gone.t0 - .06, s_puddle), (half.t0 - .06, s_half), (stop.t0 - .06, s_stop), (hill.t0 - .06, s_hill), (hill.at(12) - .05, s_pat),
         (ding.t0 - .06, s_sleep), (ding.at(4) - .08, s_tape), (ding.at(6) - .08, s_enough), (ding.at(11) - .08, s_buckle), (CLICK + .34, s_quiet), (thanks.t1 + .22, s_belted), (gps.t0 - .06, s_remember), (gps.at(5) - .06, s_nogps), (stare.t0 - .06, s_stare),
         (sun.t0 - .06, s_sunup), (sun.at(8) - .06, s_made), (sun.at(11) - .08, s_ask), (sun.at(15) - .06, s_how), (end.t0 - .08, s_end)]
START = {f.__name__: a for a, f in SHOTS}
STARTS = [a for a, _ in SHOTS] + [TOTAL]
DAY = {'s_sunup', 's_made', 's_ask', 's_how', 's_end'}

def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; SUNNY[0] = 1.0 if nm in DAY or nm == 's_lot' else 0.0
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore()
    if nm not in ('s_title', 's_lot'): night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm in DAY else 0)
    elif nm == 's_lot': k = out_back(clamp((t - STARTS[i]) / .22), 1.5); rrect_(c, 540 - 232, 154, 464, 120, 40, INK, 0); text(c, 'YESTERDAY', 540, 242, 76 * max(.05, k), SUN_L)
    draw_caption(c, CH, t, CAP_Y)

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/ep21_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
