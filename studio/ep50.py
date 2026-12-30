"""Episode 50. A true story (Mount Elbert, Colorado, October 18 and 19, 2021), told like a horror story until the last quarter. He is lost on a mountain at night, and a number he does not know keeps texting: "Where are you?" "We can see your car." "We're coming to get you." "Stay where you are." He does what everybody does with a number he does not know. In the morning the search team stands at his door, and the woman who wrote all that says the same words again. "I didn't know the number."
For people who watch twice: the four texts are whispered at night and spoken in the morning, by the same voice, word for word. The pictures come back as well: the dark shapes around his car are four people who wipe the frost off its windows, the face over the phone is hers. Whenever the five lights stop, his phone rings. The eyes on the trees are real, aspens look like that. The paper under his wiper says CALL US. The moon was really almost full that night. In the end he wears the orange jacket, and the text he sends is the first picture of the film.
python3 ep50.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots | words"""
import sys
from assets_elbert import *
from follow import night_tag, follow_button

NIGHT = 50
PLAN = [('hook', .10, .08), ('t1', .14, .40), ('title', .10, .30), ('nine', .14, .20), ('ring', .26, .24), ('t2a', .18, .12), ('t2', .14, .46), ('wrong', .12, .24), ('t3', .40, .46), ('lights', .16, .36), ('t4', .32, .18), ('dont', .10, .52), ('three', .16, .26), ('knock', .14, .90), ('her', .72, .22), ('number', .28, 1.10), ('true', .16, .30), ('rule', .14, .26), ('end', .20, 1.50)]
L, TOTAL = timeline('ep50', PLAN); TOTAL = round(TOTAL * 30) / 30; CH = [ch for ch in caption_chunks(L) if ch['key'] not in ('t1', 't2', 't3', 't4', 'title')]
hook, t1, title, nine, ring, t2a, t2, wrong, t3, lights, t4, dont, three, knock, her, number, true, rule, end = [L[k] for k, _, _ in PLAN]
SAY['soft'] = SAY['narrator']; SAY['ruth'] = rgb('FFB27A'); SAY['unknown'] = C50
M0, M1 = 1222, 1879      # 8:22 PM to 7:19 AM, sunrise on October 19, 2021
CLOCK = clock([(0, 1222), (title.t1, 1223), (ring.t0 - .261, 1223.9), (ring.t0 - .26, 1224), (ring.t1, 1225), (t2a.t0 - .181, 1225.9), (t2a.t0 - .18, 1331), (t2a.t1, 1331.9), (t2.t0 - .14, 1332), (t2.t1 + .30, 1333), (wrong.t0 - .121, 1333.9), (wrong.t0 - .12, 1346), (wrong.t1, 1391), (t3.t0 - .401, 1391.9), (t3.t0 - .40, 1400), (t3.t1 + .4, 1401), (lights.t0 - .161, 1401.9), (lights.t0 - .16, 1421), (lights.t1 + .3, 1489), (t4.t0 - .321, 1489.9), (t4.t0 - .32, 1510), (dont.t1, 1511), (three.t0 - .161, 1511.9), (three.t0 - .16, 1620), (three.at(6) - .111, 1621.9), (three.at(6) - .11, 1879), (TOTAL, 1880)])
START = {}; _now = ['']
KN50 = [knock.t1 + .02 + .17 * i for i in range(3)]      # three knocks, in the picture and in the sound
def on(l, i): return l.at(i) - START[_now[0]]
def off(l, i): return l.words[i][2] - START[_now[0]]
def hit(u, a, k=14, f=46): return math.exp(-(u - a) * k) * math.cos((u - a) * f) if u >= a else 0.0
def pop(u, a, d=.20, k=1.8): return max(0.0, out_back(ramp(u, a, a + d), k)) if u > a else 0.0
def push(c, u, d, z0, z1, x=540, y=800, sx=540, sy=800, rot=0): return view(c, lerp(z0, z1, ease(u / max(.01, d))), x, y, sx, sy, rot)
def fade(c, a, fn):
    if a <= .003: return
    c.push_group(); fn(c); c.pop_group_to_source(); c.paint_with_alpha(min(1, a))
def step50(p, k=1.0): f = lambda a: (.13 * k * math.cos(p + a), -.055 * k * max(0, math.sin(p + a))); return (f(0), f(math.pi))
def say50(c, words, u, t, y=432, size=98, x=540):
    """A text from the number he does not know, over the picture."""
    if u <= 0: return
    k = out_back(ramp(u, 0, .16), 1.6); j = 7 * math.sin(t * 96) * math.exp(-u * 5); w = max(tw(q, size) for q in words) + size * .84; h = len(words) * size * 1.02 + size * .60; spot49(c, x, y + h / 2, w * .9, h * 1.5, C50, .34 * k); c.save(); c.translate(x + j, y + h / 2); c.scale(k, k); c.translate(-w / 2, -h / 2)
    tg = 'UNKNOWN NUMBER'; rr(c, 0, -64, tw(tg, 38) + 48, 54, 27); c.set_source_rgba(*INK, .86); c.fill(); text(c, tg, 24, -24, 38, SUN_L, align='l'); path(c, ('M', -34, h + 30), ('C', 4, h + 16, 24, h - 18, 22, h - 70), ('L', 96, h - 34), ('C', 60, h + 14, 10, h + 28, -34, h + 30), 'Z'); fillc(c, 'F4F7FF'); rr(c, 0, 0, w, h, 50); fillc(c, 'F4F7FF'); [text(c, q, size * .42, size * (1.04 + 1.02 * i), size, INK, align='l') for i, q in enumerate(words)]; c.restore()
def back50(c, x, y, s, rot=0.0, lit=.8):
    """A phone from behind, with its light on the face of whoever holds it."""
    ink = mink(lit); spot49(c, x, y - 120 * s, 620 * s, 560 * s, C50, .30); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -190, -340, 380, 680, 60); fill_stroke(c, mt('3A4176', lit), 20, ink); rr(c, -160, -306, 120, 150, 34); fill_stroke(c, mt('2A2F5C', lit), 11, ink); [(c.new_path(), c.arc(-100, -266 + 66 * i, 22, 0, 7), fill_stroke(c, mt('11142E', lit), 8, mt('8A94C8', lit))) for i in (0, 1)]; c.restore()
def mitt50(c, x, y, r, m, lit=.85, col=EMBER, slv=TEAL):
    """One mitten in front of the lower corner of a phone that we see from behind. m: which side it is on."""
    ink = mink(lit); line(c, [(x + m * r * .5, y + r * .7), (x + m * r * 2.6, y + r * 15)], r * 1.75, ink); line(c, [(x + m * r * .5, y + r * .7), (x + m * r * 2.6, y + r * 15)], r * 1.45, mt(slv, lit)); c.save(); c.translate(x + m * r * .55, y + r * 1.05); c.rotate(-m * .2); rr(c, -r * .92, -r * .24, r * 1.84, r * .56, r * .22); fill_stroke(c, mt(PAPER, lit), r * .12, ink); c.restore(); oval(c, x, y, r * .84, r * .98, m * .2); fill_stroke(c, mt(col, lit), r * .13, ink); [line(c, [(x - m * r * (.70 - .02 * i), y - r * (.42 - .36 * i)), (x - m * r * (.22 - .02 * i), y - r * (.46 - .36 * i))], r * .08, mix(mt(col, lit), ink, .5)) for i in range(3)]
def reads50(c, x, y, r, t, mood='calm', look=(0, .9), lit=.26, py=2.2, hands=True, **k):
    """Him from the front, with his phone, and its light on him."""
    bust(c, x, y, r, t, hands=(None, None), mood=mood, look=look, **k); lit50(c, x, y, r, lit); back50(c, x, y + r * py, r * .0036, .02 * math.sin(t * 1.3)); (mitt50(c, x - r * .74, y + r * (py + .62), r * .40, -1), mitt50(c, x + r * .74, y + r * (py + .62), r * .40, 1)) if hands else None
def her50(c, x, y, r, t, mood='worried', look=(0, .9), lit=.80, py=2.35, **k):
    """The same picture with somebody else in it."""
    sar50(c, x, y, r, 'ruth', t, lit, look, mood, **k); lit50(c, x, y, r, .42); back50(c, x, y + r * py, r * .0036, .02 * math.sin(t * 1.3)); mitt50(c, x - r * .74, y + r * (py + .62), r * .40, -1, lit, rgb('3A4060'), ORG); mitt50(c, x + r * .74, y + r * (py + .62), r * .40, 1, lit, rgb('3A4060'), ORG)
def puffs50(c, x, y, r, t): breath(c, x, y, r, t, 1.7, .40)
SPOTS = ((206, 1236, 430, 1), (356, 1212, 386, 1), (806, 1212, 396, -1), (946, 1240, 440, -1))      # where the four of them stand around his car, at night and in the truth
# ---------------- a text ----------------
def s_first50(c, t, u, d):
    """The first picture, and the one that the last one sends."""
    with push(c, u, d, 1.0, 1.05, 540, 860, 540, 860):
        aspen50(c, t, 'night', (540, 800), clamp(.25 + u * .62), 14 * u, True, 1.0); b = math.exp(-u * 3.4); ph50(c, 540, 884, .93, -.012 + .012 * math.sin(t * 1.4), lambda g: text50(g, 1222, ('WHERE', 'ARE YOU?'), 1, 1), 1, 1, b, t); grip50(c, 540 + b * 5 * math.sin(t * 96), 884, .93, t)
def s_face50(c, t, u, d):
    """He is alone. The trees are not so sure."""
    a = on(hook, 9); lk = (0, .95) if u < a else (-.95, .1) if u < a + .42 else (.95, .1)
    with push(c, u, d, 1.0, 1.07, 540, 800): aspen50(c, t, 'night', (540, 760), 1, 0, True, .85); puffs50(c, 600, 880, 150, t); reads50(c, 540, 770, 196, t, 'calm' if u < a - .1 else 'scared', lk, tilt=.03 * math.sin(t * 2))
def s_where50(c, t, u, d):
    """This is where he is."""
    k = ease(ramp(u, 0, .85)); z = lerp(2.5, 1.0, k)
    with view(c, z, 404, 948, lerp(540, 404, k), lerp(900, 948, k)): mount50(c, 'night', t=t); himdot50(c, 404, 962, 22, t, .8 + .2 * math.sin(t * 30)); ring50(c, 404, 934, u - .10, n=4, r1=420, gap=.22, d=1.1)
    say50(c, ('WHERE ARE YOU?',), u - .06, t, 432, 100)
def s_title50(c, t, u, d):
    with push(c, u, d, 1.0, 1.05, 404, 948, 404, 948): mount50(c, 'night', t=t); himdot50(c, 404, 962, 22, t, .3)
    c.rectangle(0, 0, W, H); lgrad(c, 0, 300, 0, 1300, ((0, '0A0E2E', 0), (.35, '0A0E2E', .62), (.75, '0A0E2E', .62), (1, '0A0E2E', 0))); c.fill(); title_words(c, u - .04, 760)
# ---------------- this morning ----------------
def s_nine50(c, t, u, d):
    p = u * 13; x = lerp(560, 330, u / d)
    with push(c, u, d, 1.0, 1.05, 540, 860): lot50(c, t, 'nine', car=True, frost_=0, scale_=.86, cx=800); sign50(c, 262, 1212, 430); hero(c, x + 330, 1262, 420, feet=step50(p), hands=((.22, -.20 + .05 * math.sin(t * 12)), (-.10 - .06 * math.cos(p), .17)), facing=-1, lean=.06, mood='happy', look=(-.6, 0), sun=.0)
def s_top50(c, t, u, d):
    """The highest one in Colorado, and it does not even look like it."""
    k = .04 + .93 * ease(ramp(u, .0, d - .55))
    with push(c, u, d, 1.12, 1.0, 540, 800):
        mount50(c, 'nine', t=t); trail50(c, TEAM_WAY, 0, k, PAPER, 10, (3, 19)); x, y = along50(TEAM_WAY, k); hero(c, x, y + 6, 96, feet=step50(u * 20), facing=-1, mood='happy', look=(-.5, -.5)); q = pop(u, d - .74, .22); line(c, [(540, 474), (540, 474 - 96 * q)], 11, INK)
        if q > .02: rr(c, 540, 474 - 100 * q, 250 * q, 66 * q, 10); fill_stroke(c, EMBER, 9); text(c, '14,433 FT', 540 + 125 * q, 474 - 100 * q + 47 * q, 46 * q, PAPER)
def s_dark50(c, t, u, d):
    k = u / d; mount50(c, 'nine', t=t); fade(c, ramp(k, .10, .48), lambda g: mount50(g, 'dusk', t=t)); fade(c, ramp(k, .52, .95), lambda g: mount50(g, 'night', t=t)); sy = lerp(300, 1000, k); a = 1 - ramp(k, .3, .62); (glow(c, 210, sy, 300, rgb('FFE0A0'), .8 * a), c.new_path(), c.arc(210, sy, 44, 0, 7), fillc(c, 'FFF6D8', a)) if a > 0 and sy < 780 else None
    trail50(c, TEAM_WAY, 0, 1, PAPER, 10, (3, 19), .9 * (1 - ramp(k, .45, .95))); x, y = along50(TEAM_WAY, lerp(.92, .74, k)); himdot50(c, x, y + 6, 30, t, 0)
def s_gone50(c, t, u, d):
    """From straight above: his own steps, as long as the wind lets them."""
    lgrad(c, 0, 0, 1080, 1920, ((0, 'C9D5FF', 1), (.5, 'A3B4F2', 1), (1, '7486D2', 1))); c.paint(); R = random.Random(4)
    for i in range(16): y = R.uniform(-40, 1900); path(c, ('M', -40, y), ('C', 300, y - R.uniform(20, 90), 700, y + R.uniform(10, 80), 1120, y - R.uniform(0, 60))); st48(c, (1, 1, 1), R.uniform(8, 26), .20)
    P = dense49([(700, 1900), (640, 1640), (560, 1420), (590, 1220), (540, 1010)], 8)
    for i, (x, y) in enumerate(P[:-1]): a = clamp(1.15 - 1.5 * ramp(u, .02 + .022 * i, .22 + .022 * i)); m = 1 if i % 2 else -1; (oval(c, x + m * 34, y, 20, 32, .12 * m), fillc(c, '5468BC', .9 * a)) if a > .01 else None
    top49(c, 540, 800, 250, t, 0, 0, .55 * math.sin(u * 5.2)); drift49(c, t, 60, 1840, .9, 60, 11, 1500, (1, 1, 1))
# ---------------- it rings ----------------
def s_ring50(c, t, u, d):
    b = 1.0 if (u % .62) < .40 else 0
    with push(c, u, d, 1.0, 1.05, 540, 860, 540, 860): aspen50(c, t, 'deep', (540, 700), .8, 0, True, .9 + .1 * b); ph50(c, 540, 884, .93, .010 * math.sin(t * 2), lambda g: call50(g, t, 1), 1, 1, b, t); grip50(c, 540 + b * 6 * math.sin(t * 96), 884, .93, t)
    [soundword(c, 'BZZT', x, 560 + 60 * i, 84, C50, (u - .06 - .62 * i) if u > .06 + .62 * i else 0, .55, 20 * (-1) ** i, -20, .14 * (-1) ** i) for i, x in enumerate((150, 935, 160))]
def s_know50(c, t, u, d):
    k = ease(ramp(u, on(ring, 7) - .1, on(ring, 7) + .15))
    with push(c, u, d, 1.0, 1.05, 540, 800): aspen50(c, t, 'deep', (720, 900), .8, 40, True, .8); x, y, r = 450, 780, 200; bust(c, x, y, r, t, hands=(None, None), mood='smug' if k > .5 else 'calm', look=(.9, .5), tilt=-.10 * k); lit50(c, x, y, r, .5); back50(c, 800, 990, .62, .16); arm3(c, (x + 170, y + 360), (x + 330, y + 520), (822, 1130), 190); q = pop(u, on(ring, 7) - .04, .2); (c.save(), c.translate(210, 470), c.scale(q, q), text(c, '?', 0, 60, 190, SUN_L, stroke=16), c.restore()) if q > .02 else None
def s_decline50(c, t, u, d):
    a = on(ring, 12) + .02; go = ease(ramp(u, a - .34, a)); dn = u > a and u < a + .12; r_ = 1 if u < a + .05 else 0; b = 1.0 if r_ and (u % .62) < .40 else 0; T_ = (lerp(-274, NO50[0], go), lerp(250, NO50[1] + 6, go))
    with push(c, u, d, 1.04, 1.12, 540, 1000, 540, 985): aspen50(c, t, 'deep', (540, 700), .8, 0, True, .9); ph50(c, 540, 884, .93, 0, lambda g: call50(g, t, r_, 'no' if dn else None), 1, 1, b, t); grip50(c, 540 + b * 6 * math.sin(t * 96), 884, .93, t, thumb=(T_ if u < a + .20 else None, None))
def s_nobody50(c, t, u, d):
    with push(c, u, d, 1.0, 1.05): grid50(c, t, u)
def s_again50(c, t, u, d):
    """His pocket lights up."""
    b = 1.0 if (u % .5) < .32 else .15; p = u * 11; x = 520
    with push(c, u, d, 1.03, 1.09, 540, 900, 540, 900): aspen50(c, t, 'night', (x, 960), .9, u * 330, False, .5 * b); hero(c, x, 1262, 640, feet=step50(p), hands=((-.14 + .05 * math.cos(p), .19), (.14 - .05 * math.cos(p), .19)), lean=.10, facing=1, mood='cold', look=(.2, 1.0)); rr(c, x + 24, 962, 46, 62, 11); fill_stroke(c, mix(mix(TEAL, INK, .18), rgb('E8FBFF'), b), 7); spot49(c, x + 46, 990, 230, 230, C50, .75 * b); X = u * 330 * 1.15; [trunk50(c, 1180 - X + 620 * i, 124, 10, 21 + i, ASP['night'], 'E6ECFF', 1420, 1, None, 10) for i in range(2)]
    soundword(c, 'BZZT', 790, 940, 92, C50, u - .06, .7, 40, -30, .12)
def s_car50(c, t, u, d):
    """What one sees from the edge of the woods."""
    say = t2.t0 - START['s_car50']
    with push(c, u, d, 1.0, 1.13, 560, 1080, 560, 1080): lot50(c, t, 'night', .8, frost_=1, moon_=0) if False else lot50(c, t, 'night', .8); [sil50(c, x, y, s, 1, f, 1, 1 if i in (1, 2) else 0, .8 + .2 * math.sin(t * 3 + i), t) for i, (x, y, s, f) in enumerate(SPOTS)]
    K = '0A1034'; [trunk50(c, x + m * u * 26, w, b, sd, dict(ASP['deep'], sh='050820', mark='03051A'), K, 1960, .9) for x, w, b, sd, m in ((30, 190, 30, 3, -1), (1052, 210, -30, 12, 1))]; say50(c, ('WE CAN SEE', 'YOUR CAR.'), u - say + .04, t)
# ---------------- wrong, and wrong ----------------
def board50(c, x, y, s, words, way=1, lit=.9, size=.30):
    """A wooden arrow on a post."""
    ink = mink(lit); q = lambda v: mt(v, lit); line(c, [(x, y), (x, y - s * 1.35)], s * .13, ink); line(c, [(x, y), (x, y - s * 1.35)], s * .075, q('8A5A3A')); path(c, ('M', x - way * s * .62, y - s * 1.30), ('L', x + way * s * .46, y - s * 1.30), ('L', x + way * s * .78, y - s * 1.05), ('L', x + way * s * .46, y - s * .80), ('L', x - way * s * .62, y - s * .80), 'Z'); fill_stroke(c, q('B87A48'), s * .045, ink); text(c, words, x + way * s * .02, y - s * .95, s * size, q('FFF3D0'))
def s_trail50(c, t, u, d):
    p = u * 13; x = lerp(250, 560, u / d)
    with push(c, u, d, 1.0, 1.05, 540, 900): aspen50(c, t, 'night', (x, 900), .9, 30 + u * 60, True, 0); spot49(c, x + 160, 1180, 420, 120, rgb('FFF1C0'), .6); hero(c, x, 1262, 540, feet=step50(p), hands=((-.12, .18), (.26, -.12)), lean=.08, mood='happy', look=(.8, -.2)); board50(c, 772, 1262, 320, 'TRAIL', 1)
W1, W2, W3 = part50(WAY50, 6), part50(WAY50, 13), part50(WAY50, 21)
def s_wrong50(c, t, u, d):
    """Every way ends at the wrong end."""
    a, b = on(wrong, 7) - .02, on(wrong, 12) - .02; k = lerp(.04, W1, ease(ramp(u, 0, a - .06))) if u < a + .10 else lerp(W1, W2, ease(ramp(u, a + .10, b - .06))) if u < b + .08 else lerp(W2, W3, ease(ramp(u, b + .08, d + .5)))
    with push(c, u, d, 1.05, 1.12, 540, 850, 540, 830): map50(c, t, 1); trail50(c, WAY50, 0, k, SUN, 12, (3, 21), 1); x, y = along50(WAY50, k); [cross_(c, *along50(WAY50, w), 58, u - z) for w, z in ((W1, a), (W2, b))]; himdot50(c, x, y + 26, 34, t, 0)
def s_come50(c, t, u, d):
    """Behind him, between the trees."""
    say = t3.t0 - START['s_come50']; P_ = ((176, 884, .0), (300, 838, .16), (770, 846, .30), (892, 892, .42), (428, 742, .52))
    with push(c, u, d, 1.0, 1.10, 540, 760, 540, 760):
        aspen50(c, t, 'deep', (540, 900), 1, -10, True, .25)
        for i, (x, y, q) in enumerate(P_):
            k = ramp(u, .16 + q, .30 + q); s = lerp(8, 17, u / d); X = 540 + (x - 540) * lerp(1, 1.10, u / d) + 5 * math.sin(t * 5 + i); (spot49(c, X, y, s * 11, s * 11, rgb('EAF4FF'), .8 * k), c.new_path(), c.arc(X, y + 4 * math.sin(t * 7 + i * 2), s * k, 0, 7), fillc(c, (1, 1, 1))) if k > .02 else None
        reads50(c, 540, 1010, 168, t, 'scared' if u > say + .4 else 'calm', (0, .9) if u < say + 1.0 else (-.6, -.2))
    say50(c, ("WE'RE COMING", 'TO GET YOU.'), u - say + .04, t)
def s_lights50(c, t, u, d):
    """One picture, and everything is in it."""
    st, rg, mv = on(lights, 12) - .02, on(lights, 13) + .02, on(lights, 16) - .05; k = lerp(-.16, .34, ramp(u, 0, st)) if u < mv else lerp(.34, .58, ramp(u, mv, d)); h = lerp(.47, .600, ramp(u, 0, st)) if u < mv else lerp(.600, .70, ramp(u, mv, d)); rings = [rg + .02 + .62 * i for i in range(4) if rg + .62 * i < mv - .1]; hx, hy = along50(HIS_WAY, h); blue = max([math.exp(-((u - q) * 3.2) ** 2) if u >= q - .05 else 0 for q in rings] + [0])
    Z0, Z1 = 1.14, 1.34; zz = lerp(Z0, Z1, ease(u / d))
    with view(c, zz, 590, 900, 540, 830):
        mount50(c, 'night', t=t); lead = along50(TEAM_WAY, clamp(k + .20))
        for i in range(5):
            q = k + .20 - .062 * i
            if q > 0: x, y = along50(TEAM_WAY, q); dot50(c, x, y + (3 * math.sin(t * 9 + i * 2) if u < st or u > mv else 0), 12.0, t + i, rgb('FFF0B8'), ramp(q, 0, .03)); a = math.sin(t * 1.7 + i * 1.9) * 1.1 + math.pi * (1.0 if u > st else .75); (poly(c, [(x, y), (x + 58 * math.cos(a - .20), y + 58 * math.sin(a - .20) * .6), (x + 58 * math.cos(a + .20), y + 58 * math.sin(a + .20) * .6)]), fillc(c, 'FFF0B8', .16))
        [ring50(c, lead[0], lead[1], u - q, SUN_L, 2, 96, .14, .5, .9, 7) for q in rings]; [ring50(c, hx, hy - 26, u - q - .06, C50, 3, 250, .12, .72, 1, 9) for q in rings]; himdot50(c, hx, hy, 25, t, blue)
    [soundword(c, 'BZZT', (hx - 590) * zz + 540 - 130, (hy - 900) * zz + 830 - 120, 70, C50, u - q, .5, -14, -26, -.10) for q in rings]
def s_stay50(c, t, u, d):
    """The best advice of the whole night."""
    say = t4.t0 - START['s_stay50']; x, y, r = 540, 1130, 330
    with push(c, u, d, 1.0, 1.07, 540, 1000, 540, 1000): aspen50(c, t, 'deep', (540, 1000), 1, 0, True, .6); bust(c, x, y, r, t, hands=(None, None), mood='scared', look=(0, .5) if u < say + .8 else (.7, 0), shiver=.6, spark=1); lit50(c, x, y, r, .30)
    say50(c, ('STAY WHERE', 'YOU ARE.'), u - say + .04, t)
def s_dont50(c, t, u, d):
    """He does not."""
    k = ease(ramp(u, .02, d - .1)) ** .8; s = lerp(700, 150, k); y = lerp(1430, 1168, k); x = 540 + 40 * math.sin(u * 7) * (1 - k); aspen50(c, t, 'night', (x, y - s * .6), 1, 0, True, .3 * (1 - k)); R = random.Random(6)
    [(oval(c, x + (q - .5) * 420 * (.4 + v), y - 200 * v * (1.6 - v) + 40, 13, 7, u * 9 + q * 6), fillc(c, 'C9A04A', (1 - v) * .95)) for q, v in [(R.random(), clamp(u * 1.5 - R.random() * .5)) for _ in range(26)] if 0 < v < 1]; back49(c, x, y, s, t, walk=2.6, arms=((-.30, -.06), (.30, -.10))); soundword(c, 'NOPE NOPE NOPE', 540, 700, 78, SUN_L, u - .24, .9, 0, -46, -.05)
def s_three50(c, t, u, d):
    """They go home. He could have had a ride."""
    k = clamp(u / d); q = ease(k); lot50(c, t, 'night', .25 * (1 - q), note=True, cx=400, scale_=.94); x, y, s = lerp(900, 850, q), lerp(1206, 1112, q), lerp(270, 66, q); [(spot49(c, x + m * s * .36, y - s * .42, s * .50, s * .50, rgb('FF4A3A'), .95), rr(c, x + m * s * .36 - s * .07, y - s * .47, s * .14, s * .10, s * .03), fillc(c, 'FF6A54')) for m in (-1, 1)]; rr(c, x - s * .48, y - s * .86, s * .96, s * .78, s * .09); fillc(c, '10173E'); rr(c, x - s * .38, y - s * .80, s * .76, s * .30, s * .05); fillc(c, '2A3878'); [(rr(c, x + m * s * .36 - s * .07, y - s * .42, s * .14, s * .11, s * .03), fillc(c, 'FF5A46')) for m in (-1, 1)]
# ---------------- morning ----------------
def s_sunrise50(c, t, u, d):
    a = on(three, 11) - .06; k = ease(ramp(u, 0, .25))
    with push(c, u, d, 1.0, 1.06, 540, 850): mount50(c, 'sun', t=t); c.rectangle(-20, 1190, 1120, 900); lgrad(c, 0, 1190, 0, 1500, ((0, 'C88A86', 1), (1, '5A4468', 1))); c.fill(); board50(c, 770, 1262, 350, 'TRAIL', -1, 1); tick_(c, 890, 770, 66, u - a); hero(c, 400, 1262, 600, hands=((-.24, -.26 - .02 * math.sin(t * 13)), (.24, -.26 + .02 * math.sin(t * 13))) if u > a - .15 else ((-.15, .19), (.15, .19)), mood='laugh' if u > a - .15 else 'tired', look=(.4, 0), sun=k, halo=True)
def s_mycar50(c, t, u, d):
    """Best scraper he has ever found."""
    p = math.sin(u * 26); lot50(c, t, 'sun', 0, frost_=1 - .5 * ramp(u, .3, d), scale_=1.24, cx=520, note=u < .28)
    with view(c, 1.0, 540, 900): hero(c, 836, 1262, 520, facing=-1, hands=((-.30 + .03 * p, -.02 + .02 * p), (-.20, .06)), lean=.16, mood='happy', look=(-.8, .1), sun=1)
    if u > .28: c.save(); c.translate(664 + 16 * p, 958 + 10 * p); c.rotate(-.3 + .1 * p); rr(c, -82, -62, 164, 124, 8); fill_stroke(c, rgb('FFF6D8'), 8); text(c, 'CALL', 0, -6, 56, rgb('D8485A')); text(c, 'US!', 0, 48, 56, rgb('D8485A')); c.restore(); R = random.Random(int(t * 30)); [(c.new_path(), c.arc(650 + R.uniform(-70, 60), 970 + R.uniform(-40, 60), R.uniform(3, 9), 0, 7), fillc(c, (1, 1, 1), .9)) for _ in range(12)]
def bed50(c, t, k=1.0):
    """The headboard, a pillow, the quilt."""
    rr(c, -60, 800, 90, 460, 20); fill_stroke(c, rgb('7A4A2C'), 14); rr(c, 10, 930, 330, 190, 80); fill_stroke(c, rgb('F4F0FF'), 13)
def s_24h50(c, t, u, d):
    """Boots on."""
    f = ease(ramp(u, .0, .16)); j = 16 * hit(u, .16, 8, 30)
    with view(c, lerp(1.12, 1.18, u / d), 470, 960, 540, 860 + j):
        room50(c, t); door50(c, 0); bed50(c, t); quilt50(c, -80, 1090, 960, 420); a = lerp(-160, 0, f); line(c, [(300, 1100 + a), (640, 1112 + a)], 200, INK); line(c, [(300, 1100 + a), (640, 1112 + a)], 160, TEAL); rr(c, 330, 940 + a, 250, 120, 40); fill_stroke(c, SUN, 14); bow(c, 350, 960 + a, 70, t, .2); line(c, [(650, 1110 + a), (850, 1100 + a)], 84, INK); [(rr(c, 830, 1040 + a + 66 * i, 78, 104, 34), fill_stroke(c, EMBER, 13)) for i in (0, 1)]; head(c, 190, 1010 + a, 118, 'tired', (0, .4), -1.18, 1.0, sun=1, halo=False); rr(c, -80, 1150, 960, 360, 44); c.save(); c.clip(); quilt50(c, -80, 1090, 960, 420); c.restore()
        z = u - .5; [soundword(c, 'Z', 250 + 50 * i, 830 - 30 * i, 60 + 24 * i, PAPER, z - .28 * i, 1.0, 40, -70, .1, step_=0) for i in range(4)]
def s_knock50(c, t, u, d):
    """Three shadows under the door."""
    up = ease(ramp(u, .12, .34)); kn = [q - START['s_knock50'] for q in KN50]; j = sum(9 * hit(u, q, 18, 60) for q in kn)
    with push(c, u, d, 1.0, 1.10, 640, 860, 560, 850):
        room50(c, t); c.rectangle(640, 1150, 340, 24); fillc(c, 'FFF6D8'); [(rr(c, x + 3 * math.sin(t * 3 + x), 1148, 44, 26, 4), fillc(c, '3A2438')) for x in (668, 720, 790, 842, 900, 948)]; door_y = 0; c.save(); c.rectangle(600, 420, 420, 728); c.clip(); c.translate(j * .5, 0); door50(c, 0); c.restore(); bed50(c, t); bust(c, 230, lerp(1010, 880, up), 128, t, hands=(None, None), pack=False, mood='scared' if up > .5 else 'tired', look=(.95, .1), sun=1, blink=0 if up > .3 else 1, shiver=.4); quilt50(c, -80, lerp(1100, 986, up), 640, 1100); [sleeve(c, (230 + m * 60, 1200), (230 + m * 96, 1000), 118, m) for m in (-1, 1)] if up > .5 else None
    [soundword(c, 'KNOCK', 760 + 70 * (i % 2), 560 + 96 * i, 82, PAPER, u - q, .8, 20, -20, .08 * (-1) ** i) for i, q in enumerate(kn)]
def trio50(c, t, k=1.0, mood=('tired', 'calm', 'tired'), look=(-.7, .1), talk=0, lit=1.0, cx=800, r=1.0, y=0):
    sar50(c, cx - 112 * r, 690 + y, 92 * r, 'gus', t, lit, look, mood[1], mud=1); sar50(c, cx + 116 * r, 706 + y, 84 * r, 'kid', t, lit, look, mood[2], mud=1); sar50(c, cx, 770 + y, 98 * r, 'ruth', t, lit, look, mood[0], talk, mud=1, hands=((-.9, 2.3), (.9, 2.4)))
def s_open50(c, t, u, d):
    """First only shapes. Then he sees who it is."""
    k = ease(ramp(u, .08, .46)); lt = ease(ramp(u, .48, .80))
    with push(c, u, d, 1.06, 1.22, 700, 840, 560, 830):
        room50(c, t); c.save(); c.rectangle(640, 440, 340, 732); c.clip(); trio50(c, t, lit=1.0); c.set_source_rgba(*rgb('241A44'), .92 * (1 - lt)); trio = None; c.restore()
        if lt < .98: c.save(); c.rectangle(640, 470, 340, 702); c.clip(); c.push_group(); trio50(c, t); g = c.pop_group(); c.set_source_rgba(.13, .10, .26, .96 * (1 - lt)); c.mask(g); c.restore()
        door50(c, k); (glow(c, 810, 780, 560, rgb('FFF0C0'), .45 * k)); bed50(c, t); bust(c, 230, 880, 128, t, hands=(None, None), pack=False, mood='scared' if lt < .5 else 'shock', look=(.95, -.1), sun=1); quilt50(c, -80, 986, 640, 1100)
# ---------------- the same night, from the other side ----------------
def s_her150(c, t, u, d):
    """His picture, only with her in it."""
    with push(c, u, d, 1.0, 1.06, 540, 800): lot50(c, t, 'night', .4, cx=760, scale_=.8); c.rectangle(-20, -20, 1120, 1960); fillc(c, '0A1038', .42); [spot49(c, x, y, 90, 90, rgb('FFF0C0'), .9) for x, y in ((170, 960), (300, 930), (930, 950))]; puffs50(c, 610, 880, 150, t); her50(c, 540, 770, 188, t, 'worried', (0, .95), tilt=.03 * math.sin(t * 2), lamp=.7)
def s_her250(c, t, u, d):
    """The same four, and what they are really doing there."""
    p = math.sin(t * 13); W_ = (('gus', 0), ('ana', 1), ('ruth', 2), ('kid', 3))
    with push(c, u, d, 1.08, 1.16, 560, 1060, 560, 1000):
        lot50(c, t, 'night', 1.0, frost_=1 - .7 * ramp(u, 0, d)); [sarw50(c, x, y, s, w, t, 0, .92, f, .8, pole=False, lean=.10, look=(.6, .3), mood='worried', hands=((f * .30, .02 + .02 * p), (f * .24, .10)) if i in (1, 2) else ((f * .08, .22), (f * .16, -.02 if i == 0 else .20))) for (x, y, s, f), (w, i) in zip(SPOTS, W_)]
def s_her350(c, t, u, d):
    """They really were coming to get him."""
    with push(c, u, d, 1.0, 1.06, 540, 850): mount50(c, 'night', -90 - u * 30, t=t); path(c, ('M', -40, 1330), ('C', 260, 1250, 700, 1010, 1140, 900), ('L', 1140, 2000), ('L', -40, 2000), 'Z'); lgrad(c, 0, 900, 0, 1500, ((0, 'C4D0FF', 1), (1, '5568B8', 1))); c.fill(); [sarw50(c, 150 + 190 * i + 26 * u, 1268 - 78 * i - 10 * u, 430, w, t + .23 * i, 1, .90, 1, .9, beam=.7, lean=.30, look=(.5, -.2), mood='call' if i % 2 == 0 else 'worried', up=.10) for i, w in enumerate(('hal', 'kid', 'gus', 'ana', 'ruth'))]; drift49(c, t, 700, 1300, .7, 34, 4, -1300)
def s_us50(c, t, u, d):
    with push(c, u, d, 1.0, 1.05, 540, 800):
        c.set_source_rgb(*rgb('FFE9B8')); c.paint(); glow(c, 540, 640, 900, (1, 1, 1), .8); rr(c, -60, -60, 130, 2100, 0); fill_stroke(c, rgb('6E4428'), 14); rr(c, 1010, -60, 130, 2100, 0); fill_stroke(c, rgb('6E4428'), 14); sar50(c, 268, 610, 150, 'gus', t, 1, (.4, .1), 'tired', mud=1); sar50(c, 830, 630, 138, 'kid', t, 1, (-.4, .1), 'tired', mud=1); sar50(c, 540, 760, 186, 'ruth', t, 1, (0, 0), 'tired', talk_amt(her, t), mud=1, hands=(None, (.95, 2.0))); ph50(c, 742, 1090, .30, .10, lambda g: thread50(g, ((('WHERE ARE YOU?',), 1, '8:22 PM'), (('WE CAN SEE', 'YOUR CAR.'), 1, '10:12 PM'), (("WE'RE COMING", 'TO GET YOU.'), 1, '11:20 PM'), (('STAY WHERE', 'YOU ARE.'), 1, '1:10 AM')), size=58, head_='YOU', dark=0), 1, .3)
def s_number50(c, t, u, d):
    """He knows how that sounds."""
    a = on(number, 3); s_ = u > a; x, y, r = 540, 790, 196
    with push(c, u, d, 1.0, 1.07, 540, 800):
        room50(c, t); bust(c, x, y, r, t, hands=(None, None), pack=False, mood='sad' if s_ else 'shock', look=(-.7, .5) if s_ else (0, -.1), sun=1, tilt=.07 * s_, talk=talk_amt(number, t) if s_ else 0)
        if s_: sleeve(c, (x + r * .95, y + r * 2.2), (x + r * .90, y + r * .22 + 8 * math.sin(t * 9)), r, 1)
        for m in (-1, 1):      # the quilt around his shoulders
            up = m > 0 and s_; path(c, ('M', x + m * r * 1.9, y + r * 9), ('C', x + m * r * 1.9, y + r * 1.9, x + m * r * 1.35, y + r * (1.75 if up else 1.15), x + m * r * .72, y + r * (1.55 if up else 1.08)), ('L', x + m * r * .30, y + r * 9), 'Z'); c.save(); c.clip_preserve(); quilt50(c, x + (m - 1) * r + (r * .1 if m > 0 else 0), y + r * .9, r * 2.0, r * 8); c.restore(); path(c, ('M', x + m * r * 1.9, y + r * 9), ('C', x + m * r * 1.9, y + r * 1.9, x + m * r * 1.35, y + r * (1.75 if up else 1.15), x + m * r * .72, y + r * (1.55 if up else 1.08)), ('L', x + m * r * .30, y + r * 9), 'Z'); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke()
def s_stare50(c, t, u, d):
    """Fourteen hours."""
    bl = 1.0 if .30 < u < .42 else 0; q = u > d - .30
    with push(c, u, d, 1.0, 1.10, 540, 760): c.set_source_rgb(*rgb('FFE9B8')); c.paint(); glow(c, 540, 640, 900, (1, 1, 1), .7); [sar50(c, x, y, r, w, t, 1, (0, .05), 'laugh' if w == 'kid' and q else 'blank', blink=bl if w == 'ana' else 0, mud=1, tilt=.12 * q * (w == 'kid')) for x, y, r, w in ((190, 560, 130, 'hal'), (884, 560, 134, 'gus'), (536, 520, 122, 'ana'), (330, 850, 156, 'ruth'), (740, 856, 150, 'kid'))]
def s_true50(c, t, u, d):
    """Everything in ink is true. The rest is in pencil."""
    z = on(true, 6); k = ease(ramp(u, z - .40, z - .02)) * (1 - ease(ramp(u, z + 1.35, z + 1.75)))
    with push(c, u, d, 1.0, 1.05, 540, 800):
        mount50(c, 'nine', t=t); c.rectangle(-20, -20, 1120, 1960); fillc(c, 'FFF3D8', .28); x, y = card50(c, u, t, u - on(true, 1), u - z, (u - .34) / .42, ease(ramp(u, on(true, 4) - .05, on(true, 5) + .3)))
        if k > .01: j = 6 * math.sin(t * 46) if z < u < z + .8 else 0; X, Y = x + 460 * (1 - k), y + 700 * (1 - k) + j; line(c, [(X, Y), (X + 92, Y + 104)], 40, INK); line(c, [(X + 20, Y + 23), (X + 92, Y + 104)], 24, SUN); line(c, [(X + 4, Y + 5), (X + 13, Y + 15)], 12, rgb('5A6478')); arm3(c, (X + 420, Y + 700), (X + 330, Y + 330), (X + 104, Y + 122), 250)
def s_rule50(c, t, u, d):
    """The same woods, if one stays where one is."""
    a, b = on(rule, 4), on(rule, 10); P_ = ((150, 770), (318, 716), (690, 704), (846, 742), (968, 800)); k = ease(ramp(u, a, d))
    with push(c, u, d, 1.0, 1.06, 540, 900): aspen50(c, t, 'night', (540, 900), 0, 0, True, .35 * (u > b)); [(spot49(c, lerp(x, 540 + (x - 540) * .82, k), y + 60 * k, 60 + 130 * k, 60 + 130 * k, SUN_L, .8 * ramp(u, a + .08 * i, a + .3 + .08 * i)), c.new_path(), c.arc(lerp(x, 540 + (x - 540) * .82, k), y + 60 * k, 5 + 13 * k, 0, 7), fillc(c, 'FFF8DC', ramp(u, a + .08 * i, a + .3 + .08 * i))) for i, (x, y) in enumerate(P_)]; sit(c, 540, 1230, 460, t, hug=1.0 if u < b - .2 else .6, mood='calm', look=(0, .5) if u > b - .2 else (0, 0)); q = pop(u, b - .06, .2)
    tick_(c, 846, 520, 74, u - on(rule, 7)); (say911(c, q) if q > .02 else None)
def say911(c, q): c.save(); c.translate(300, 500); c.scale(q, q); rr(c, -160, -86, 320, 172, 50); fill_stroke(c, rgb('2FC46A'), 11, PAPER); horn50(c, -98, 0, 40, 0); text(c, '911', 42, 38, 108, PAPER); c.restore()
def s_pick50(c, t, u, d):
    a = on(rule, 20) + .06; go = ease(ramp(u, a - .42, a)); T_ = (lerp(274, YES50[0], go), lerp(250, YES50[1] + 6, go)); b = 1.0 if u < a and (u % .62) < .40 else 0
    with push(c, u, d, 1.0, 1.07, 540, 880, 540, 880): aspen50(c, t, 'night', (540, 700), 0, 0, True, .9); ph50(c, 540, 884, .93, 0, lambda g: call50(g, t, 1, 'yes' if u > a else None), 1, 1, b, t); (glow(c, 540 + .93 * YES50[0], 884 + .93 * YES50[1], 260, rgb('5CF08A'), .6 * ramp(u, a, a + .1)) if u > a else None); grip50(c, 540 + b * 6 * math.sin(t * 96), 884, .93, t, thumb=(None, T_))
    soundword(c, 'HELLO?', 540, 480, 130, rgb('8DF5A9'), u - a - .04, .9, 0, -20, -.05)
def s_last50(c, t, u, d):
    """Tonight it is somebody else's turn, and his."""
    send = end.t1 - START['s_last50'] + .30; k = ease(ramp(u, send, send + .42)); fx, fy = 214, 846
    with push(c, u, d, 1.0, 1.05, 540, 850):
        mount50(c, 'night', t=t); [dot50(c, *along50(TEAM_WAY, .16 + .012 * u + .06 * i), 8, t + i, rgb('FFF0B8')) for i in range(4)]; q = ramp(u, send + .36, send + .46); dot50(c, fx, fy, 7, t, mix(SUN_L, C50, q), .85); (ring50(c, fx, fy, u - send - .38, C50, 3, 210, .16, .8, 1, 8) if q > 0 else None)
        x, y, r = 610, 800, 176; spot49(c, x - 330, y + 420, 420, 420, rgb('FF9A2E'), .5); him50(c, x, y, r, t, .8, hands=(None, None), mood='calm', look=(0, .9) if u < send else (-.9, -.1), tilt=0 if u < send else -.06); lit50(c, x, y, r, .22 if u < send + .1 else .10); back50(c, x, y + r * 2.2, r * .0036, .03); mitt50(c, x + r * .74, y + r * 2.82, r * .40, 1, .9, EMBER, ORG); mitt50(c, x - r * .74, y + r * 2.82 - (10 * abs(math.sin(u * 16)) if u < send else 0), r * .40, -1, .9, EMBER, ORG); path(c, ('M', -40, 1960), ('L', -40, 1262), ('C', 60, 1206, 300, 1200, 366, 1262), ('C', 420, 1330, 430, 1600, 470, 1960), 'Z'); fill_stroke(c, rgb('2A3878'), 13); [line(c, [(a_, 1300 + 40 * i), (a_ + 90, 1290 + 40 * i)], 8, rgb('4A5CAC'), .7) for i, a_ in enumerate((40, 180))]; lamp46(c, 204, 1236, 250, t, .8); bow(c, 204, 1016, 76, t, .6)
        if u > send - 1.0:
            n = 'WHERE ARE YOU?'; m = int(clamp((u - send + 1.0) / .86) * len(n)); w = tw(n, 74) + 70; X, Y = lerp(560, fx, k), lerp(500, fy, k); z = lerp(1, .06, k)
            if k < .98: c.save(); c.translate(X, Y); c.scale(z, z); rr(c, -w / 2, -66, w, 132, 46); fillc(c, 'F4F7FF' if u > send - .06 else 'C9D2F6'); text(c, n[:m], -w / 2 + 35, 27, 74, INK, align='l'); c.restore()
SHOTS = [(0, s_first50), (hook.at(5) - .10, s_face50), (t1.t0 - .12, s_where50), (title.t0 - .12, s_title50),
         (nine.t0 - .12, s_nine50), (nine.at(8) - .10, s_top50), (nine.at(12) - .12, s_dark50), (nine.at(16) - .10, s_gone50),
         (ring.t0 - .24, s_ring50), (ring.at(4) - .10, s_know50), (ring.at(9) - .08, s_decline50), (ring.at(14) - .10, s_nobody50),
         (t2a.t0 - .18, s_again50), (t2.t0 - .14, s_car50), (wrong.t0 - .12, s_trail50), (wrong.at(4) - .10, s_wrong50), (t3.t0 - .40, s_come50), (lights.t0 - .16, s_lights50), (t4.t0 - .32, s_stay50), (dont.t0 - .10, s_dont50),
         (three.t0 - .16, s_three50), (three.at(6) - .11, s_sunrise50), (three.at(13) - .10, s_mycar50), (three.at(16) - .10, s_24h50), (knock.t0 - .14, s_knock50), (her.t0 - 1.14, s_open50),
         (her.t0 - .12, s_her150), (her.at(3) - .16, s_her250), (her.at(8) - .16, s_her350), (her.at(13) - .22, s_us50), (number.t0 - .26, s_number50), (number.t1 + .16, s_stare50),
         (true.t0 - .16, s_true50), (rule.t0 - .14, s_rule50), (rule.at(11) - .10, s_pick50), (end.t0 - .20, s_last50)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]; [ch.__setitem__('t1', q) for ch in CH for q in STARTS if ch['words'][-1][2] - .02 < q < ch['t1']]
NOCLOCK = {'s_title50', 's_nine50', 's_top50', 's_dark50', 's_gone50', 's_nobody50', 's_true50', 's_rule50', 's_pick50'}
NIGHTAGAIN = {'s_her150': 1222, 's_her250': 1332, 's_her350': 1400, 's_last50': 1222}
HOURS = {'s_mycar50': '8:52 AM', 's_24h50': '9:30 AM', 's_knock50': '9:31 AM', 's_open50': '9:31 AM', 's_us50': '9:32 AM', 's_number50': '9:32 AM', 's_stare50': '9:32 AM'}
def dayclock50(c, s_, t):
    """The night is over, so the bar is full. Only the hour goes on."""
    hm, ap = s_.split(); y = 214; rr(c, 84, y - 62, 912, 124, 62); c.set_source_rgba(*INK, .82); c.fill(); text(c, hm, 122, y + 25, 74, PAPER, align='l'); text(c, ap, 128 + tw(hm, 74), y + 25, 36, SUN, align='l'); x0, x1 = 396, 938; g = cairo.LinearGradient(x0, 0, x1, 0); [g.add_color_stop_rgb(q, *rgb(k)) for q, k in ((0, '7C8BFF'), (.6, 'C25BB4'), (1, 'FFC23D'))]; c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(16); c.set_source(g); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
    c.save(); c.translate(x1, y); c.rotate(t * .6); c.set_source_rgb(*SUN); [(c.save(), c.rotate(i * math.pi / 4), rr(c, -4, -44, 8, 15, 4), c.fill(), c.restore()) for i in range(8)]; c.new_path(); c.arc(0, 0, 25, 0, 7); c.fill(); c.restore()
def draw(c, t):
    c.set_source_rgb(*rgb('10143A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; u = t - STARTS[i]
    c.save(); f(c, t, u, STARTS[i + 1] - STARTS[i]); c.restore()
    if nm in HOURS: dayclock50(c, HOURS[nm], t)
    elif nm in NIGHTAGAIN: night_clock(c, NIGHTAGAIN[nm], M0, M1)
    elif nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm == 's_sunrise50' else 0)
    night_tag(c, NIGHT); draw_caption(c, CH, t, CAP_Y); follow_button(c, t - TOTAL + .95, y=1296) if t > TOTAL - .95 else None
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep50_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]; [print(round(ch['t0'], 2), ch['key'], [w[0] for w in ch['words']]) for ch in CH]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
