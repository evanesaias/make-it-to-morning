"""Episode 51. Black ice on a bridge at one in the morning. The road looks wet and nothing splashes, so it is ice. He does everything right: no brakes, foot off the gas, he looks where he wants to go and steers there gently. And he slides. Then somebody sweeps in front of his car, an old lady shouts "Don't touch anything!", and at the far end stands somebody barefoot, with a light. The car stops one inch from his toes. Then comes the next one, all night. At sunrise he sees what he is parked on: rings, blue, white and red. They play curling with cars, and he lies on the button. "Nobody was saving you. They were aiming."
For people who watch twice: all cars are red or yellow and have a handle on the roof, from the first picture on. Three brooms lean at the sign, and in the last picture only two, because he has the third one. The light at the far end is there in the first picture. In the light of his headlights one can see a little of the rings. Two stones are knitted into the lady's cardigan. "Hurry hard" is what one shouts in curling. Yellow has three cars nearer to the middle than red, and the scoreboard says so. "Nobody's got a scratch" is about the cars.
python3 ep51.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots | words"""
import sys
from assets_curl import *
from follow import night_tag, follow_button

NIGHT = 51
PLAN = [('hook', .10, .06), ('title', .08, .26), ('bridge', .12, .20), ('slide', .14, .44), ('sweep', .16, .44), ('who', .14, .20), ('window', .12, .10), ('lady', .16, .44), ('light', .14, .28), ('stop', .14, .72), ('stay', .16, .14), ('all', .10, .50), ('sun', .24, .50), ('aim', .20, .54), ('list', .20, .40), ('end', .22, 1.46)]
L, TOTAL = timeline('ep51', PLAN); TOTAL = round(TOTAL * 30) / 30; CH = [ch for ch in caption_chunks(L) if ch['key'] != 'title']
hook, title, bridge, slide, sweep, who_, window, lady, light, stop, stay, all_, sun, aim, list_, end = [L[k] for k, _, _ in PLAN]
SAY['soft'] = SAY['narrator']; SAY['skip'] = rgb('FF9AB0')
M0, M1 = 72, 449      # 1:12 AM to 7:29 AM, sunrise in Minnesota on February 12
CLOCK = clock([(0, 72), (bridge.t0, 72.4), (slide.t0, 73), (sweep.t0, 73.6), (who_.at(9), 74), (light.t0, 74.8), (stop.t1, 76), (stay.at(8), 77), (stay.at(9) - .05, 78), (stay.at(9), 101), (all_.t0 - .10, 104), (all_.at(3), 152), (all_.at(7), 214), (all_.at(9), 340), (all_.at(10) - .11, 372), (all_.at(10) - .10, 384), (all_.t1 + .30, 392), (sun.t0 - .222, 393), (sun.t0 - .22, 438), (sun.at(2), 449), (TOTAL, 450)])
START = {}; _now = ['']
INCH = stop.at(8) + .30      # when the car stands still, in the picture and in the sound
def on(l, i): return l.at(i) - START[_now[0]]
def hit(u, a, k=14, f=46): return math.exp(-(u - a) * k) * math.cos((u - a) * f) if u >= a else 0.0
def pop(u, a, d=.20, k=1.8): return max(0.0, out_back(ramp(u, a, a + d), k)) if u > a else 0.0
def push(c, u, d, z0, z1, x=540, y=800, sx=540, sy=800, rot=0): return view(c, lerp(z0, z1, ease(u / max(.01, d))), x, y, sx, sy, rot)
def fade(c, a, fn):
    if a <= .003: return
    c.push_group(); fn(c); c.pop_group_to_source(); c.paint_with_alpha(min(1, a))
SW = 15.0      # how fast they sweep (radians a second)
def duo51(c, x, y, s, t, gap=.60, hard=1.0, moods=('work', 'work'), who=('earl', 'dot'), lit=.92):
    """Two people sweep, brooms toward each other."""
    sweep51(c, x - s * gap, y, s, who[0], t * SW, 1, lit, moods[0], t, hard=hard); sweep51(c, x + s * gap, y, s, who[1], t * SW + 1.7, -1, lit, moods[1], t, hard=hard)
def cab(c, t, mood='calm', look=(0, 0), turn=0.0, z0=1.22, z1=1.30, k=0.0, lit=.72, talk=0.0, belt=1.0, blink=0.0, tilt=0.0, after=None, flash=0.0, sy=800, sky='night', shiver=0.0):
    """Him behind the windshield."""
    with view(c, lerp(z0, z1, ease(k)), 776, 860, 540, sy):
        def him(g, x, y, r):
            bust(g, x, y, r, t, hands=(None, None), mood=mood, look=look, pack=False, talk=talk, blink=blink, tilt=tilt, shiver=shiver, halo=False); (line(g, [(x - r * 1.10, y + r * 1.25), (x + r * .80, y + r * 3.4)], r * .30, INK), line(g, [(x - r * 1.10, y + r * 1.25), (x + r * .80, y + r * 3.4)], r * .17, rgb('AEB6CE'))) if belt > .02 else None
        cab31(c, t, him=him, lit=lit, rain=0, sky=sky, flash=flash, hood=True)
        for m in (-1, 1): a = m * .80 + turn; X, Y = 790 + 232 * math.sin(a), 1352 - 232 * math.cos(a); line(c, [(776 + m * 118, 1210), (776 + m * 205, 1330), (X, Y)], 96, INK); line(c, [(776 + m * 118, 1210), (776 + m * 205, 1330), (X, Y)], 66, mt(TEAL, .9)); oval(c, X, Y, 52, 48); fs48(c, mt(EMBER, .95), 13)
    if after: after(c)
def shh(c, t, u, P, size=88, per=.42, col=PAPER, life=.5):
    """The sound of brooms, once per stroke, now here and now there."""
    i = int(u / per); [soundword(c, 'SHH', *P[(i - j) % len(P)], size, col, u - (i - j) * per, life, 26 * (-1) ** (i - j), -26, .10 * (-1) ** (i - j)) for j in (0, 1) if i - j >= 0]
# ---------------- the road looks wet ----------------
def first51(c, t, car=True, brooms=3, u=0.0, him=True, lights=1.0, sign=True):
    """The first picture, and the last one."""
    v = Street49(z=-10.0 + .5 * u, y=2.35, x=.9, f=1000, hx=470, hy=790); bridge51(c, v, t, 'night', moon_=(912, 352), rings=.14, beam=.8 * lights, bz=-1.0, bx=2.1)
    if sign: x, y = v.P(4.35, 0, -2.0); icesign51(c, x, y, 2.70 * v.k(-2.0), .95, brooms)
    return v
def s_road51(c, t, u, d):
    with push(c, u, d, 1.0, 1.06, 560, 960, 545, 960): v = first51(c, t, u=u); z = -4.2 + .5 * u; x, y = v.P(2.1, 0, z); tail51(c, x, y + 3 * math.sin(t * 31), 1.95 * v.k(z), 'y', t, .92, him=True, look=.6 * math.sin(t * 1.4))
def s_tire51(c, t, u, d):
    """A wheel at forty miles an hour, and not one drop."""
    a = on(hook, 6) - .12
    with push(c, u, d, 1.0, 1.06, 505, 960): tire51(c, t, u * 21, ease(ramp(u, a - .30, a)), .92); cross_(c, 150, 950, 62, u - a); cross_(c, 870, 950, 62, u - a - .10)
def s_water51(c, t, u, d):
    a = on(hook, 9); cab(c, t, 'shock' if u > a - .05 else 'calm', (0, .9) if u < a - .05 else (0, .1), k=u / d, z0=1.30, z1=1.42, shiver=.5 * (u > a))
def s_brake51(c, t, u, d):
    """The one thing his foot wants to do."""
    a = on(hook, 12) - .04; j = 8 * math.sin(t * 60) * (u < a)
    with push(c, u, d, 1.0, 1.06, 560, 800): footwell51(c); pedal51(c, 560, 880, 420, None, 0, foot=(-.06, -.36 - .05 * math.sin(t * 9), -.14 + .02 * math.sin(t * 13))); text(c, 'BRAKE', 690, 1140, 120, PAPER, stroke=22); cross_(c, 600 + j * .3, 770, 196, u - a)
def s_title51(c, t, u, d):
    with push(c, u, d, 1.0, 1.05, 540, 1000): wide51(c, t, lerp(.12, .24, u / d), y=1150)
    title_words(c, u - .04, 640)
# ---------------- why ----------------
def s_cut51(c, t, u, d):
    a = on(bridge, 3) - .06; x = lerp(150, 300, ease(u / 1.2)) if u < a + .5 else lerp(300, 760, ease(ramp(u, a + .5, d + .3)))
    with push(c, u, d, 1.0, 1.05, 540, 860): cut51(c, t, u, cold=ramp(u, a - .1, a + .4), warm=ramp(u, .1, .5), ice=ease(ramp(u, .25, a - .1)), car=x)
def panel51(c, y, h, t, spd, where, k):
    """One of two pictures: a car, the edge of the bridge and how fast it is. where: x of the car."""
    c.save(); rr(c, 60, y, 960, h, 40); c.set_source_rgb(*INK); c.set_line_width(22); c.stroke_preserve(); c.clip(); lgrad(c, 0, y, 0, y + h, ((0, '14205C', 1), (1, '4460BC', 1))); c.paint(); g = y + h - 92; c.rectangle(60, g, 470, 200); fillc(c, '39406E'); c.rectangle(60, g + 34, 460, 200); fillc(c, 'A8653C'); c.rectangle(530, g, 500, 38); fillc(c, 'CFE6FF'); c.rectangle(530, g + 26, 500, 30); fillc(c, '4A5EAA'); [line(c, [(545 + 74 * i, g + 56), (582 + 74 * i, g + 100), (619 + 74 * i, g + 56)], 9, rgb('6E86D6')) for i in range(8)]; line(c, [(60, g), (530, g)], 11, INK); line(c, [(530, g), (1030, g)], 11, INK); [line(c, [(560 + 150 * i, g), (560 + 150 * i, y - 20)], 16, rgb('5A74C8')) for i in range(5)]; icesign51(c, 470, g, 190, .95, 0)
    side51(c, where, g - 2, 330, 'hatch', 'y', t, .97, him=dict(mood='happy' if k > 0 else 'shock', look=(.7, 0)), beams=.7); X, Y, R = 900, y + 118, 88; c.new_path(); c.arc(X, Y, R, 0, 7); fs48(c, 'F6F9FF', 13); [line(c, [(X + (R - 26) * math.cos(a), Y + (R - 26) * math.sin(a)), (X + (R - 14) * math.cos(a), Y + (R - 14) * math.sin(a))], 7, INK) for a in [math.pi * (.80 + 1.4 * i / 8) for i in range(9)]]; a = math.pi * (.80 + 1.4 * spd); line(c, [(X, Y), (X + (R - 24) * math.cos(a), Y + (R - 24) * math.sin(a))], 15, rgb('F0283C')); c.new_path(); c.arc(X, Y, 13, 0, 7); fillc(c, INK); c.restore()
def s_slow51(c, t, u, d):
    a, b = on(bridge, 12), on(bridge, 15); c.set_source_rgb(*rgb('0E1540')); c.paint(); s1 = lerp(.72, .22, ease(ramp(u, .15, a + .15))); panel51(c, 352, 420, t, s1, lerp(200, 290, ease(u / 1.4)), 1); tick_(c, 170, 480, 74, u - a - .10)
    k = ease(ramp(u, b - .20, b)); c.save(); c.translate(0, 300 * (1 - k)); fade(c, k, lambda g: (panel51(g, 806, 420, t, lerp(.72, .30, ramp(u, b, b + .4)), 700 + 24 * math.sin(t * 9), 0), cross_(g, 170, 934, 62, u - b - .16))) if k > .01 else None; c.restore()
def s_late51(c, t, u, d):
    """And there goes the sign."""
    k = u / d; v = Street49(z=lerp(-7.2, 1.5, k ** 1.3), y=1.9, x=2.2, f=900, hx=540, hy=790); bridge51(c, v, t, 'night', moon_=(200, 420), rings=.12)
    z = v.z + lerp(4.4, .9, ease(k)); x, y = v.P(4.1 + .3 * k, 0, z); icesign51(c, lerp(560, 1500, ease(ramp(k, .30, .95))), lerp(1290, 1900, k), lerp(900, 1700, k), .95, 3, .02); frame51(c, .55)
# ---------------- hands off everything but the wheel ----------------
def s_gas51(c, t, u, d):
    a = on(slide, 2) - .04; k = ease(ramp(u, a, a + .28))
    with push(c, u, d, 1.0, 1.05, 560, 800): footwell51(c); pedal51(c, 560, 880, 420, None, .9 * (1 - k), foot=(-.04 - .34 * k, -.12 - .22 * k, -.10 - .22 * k), col='3E7A5A'); text(c, 'GAS', 690, 1130, 120, PAPER, stroke=22); tick_(c, 880, 560, 92, u - on(slide, 4) + .02)
def deck_ahead(c, t, u, z0, rings=.16, over=None, turn=0.0, y=1.5, sway=0.0, hy=760, bright=1.0):
    v = Street49(z=z0, y=y, x=sway, f=1000, hx=540 - 160 * turn, hy=hy); bridge51(c, v, t, 'night', beam=bright, bz=z0 + 1, rings=rings, over=(lambda g: over(g, v)) if over else None, moon_=(210, 440)); return v
def s_steer51(c, t, u, d):
    a, b, g_ = on(slide, 6), on(slide, 12), on(slide, 14); tn = .16 * math.sin((u - b) * 2.2) * ramp(u, b, b + .3) if u > b else 0
    with push(c, u, d, 1.0, 1.06, 540, 760):
        v = deck_ahead(c, t, u, 6 + u * 2.6, .15, turn=.10 * math.sin(u * 1.3)); k = ease(ramp(u, a, a + .5)); hx = v.hx
        if k > .01:      # where he looks
            P = [(lerp(540, hx, q) + 10 * math.sin(q * 3), lerp(1100, 800, q)) for q in [i / 20 for i in range(int(20 * k) + 1)]]; [(oval(c, x, y, lerp(17, 5, i / 20), lerp(12, 4, i / 20)), fs48(c, SUN, 5)) for i, (x, y) in enumerate(P) if (i + int(t * 9)) % 2 == 0]; r = 46 + 5 * math.sin(t * 7); c.new_path(); c.arc(hx, 762, r * k, 0, 7); c.set_source_rgb(*INK); c.set_line_width(18); c.stroke_preserve(); c.set_source_rgb(*SUN); c.set_line_width(9); c.stroke()
        dash51(c, t, tn, clock_='1:13'); frame51(c)
def s_slide51(c, t, u, d):
    """From above he looks exactly like something else, but it is too dark to see that."""
    a = on(slide, 18); k = ramp(u, 0, d); y = lerp(1180, 720, k ** .8); x = 540 + 46 * math.sin(k * 2.6); rot = .25 + 2.5 * ease(k)
    with push(c, u, d, 1.10, 1.0, 540, 900): deck51(c, t, 'night', cy=-260, rings=.13, dy=lerp(0, 620, k)); [line(c, [(x + m * 34 + 6 * math.sin(i * .3), y + 60 + 34 * i), (x + m * 34 + 7 * math.sin(i * .33), y + 86 + 34 * i)], 7, (1, 1, 1), .34 * (1 - i / 26)) for m in (-1, 1) for i in range(26)]; top51(c, x, y, 330, rot, 'y', .95, beams=.9)
    soundword(c, 'WHEEEE', x + 10, y - 260, 78, PAPER, u - a + .05, 1.1, 60, -40, -.10)
def s_hear51(c, t, u, d):
    a = on(sweep, 3); lk = (0, 0) if u < a else (-.95, .2) if (u - a) % .84 < .42 else (.95, .2)
    cab(c, t, 'scared' if u > a + .1 else 'calm', lk, .05 * math.sin(t * 3), k=u / d, z0=1.26, z1=1.36); shh(c, t, u - a, ((190, 560), (890, 620), (240, 1010), (850, 470)), 104)
# ---------------- people with brooms ----------------
def s_brooms51(c, t, u, d):
    b = on(who_, 8); z0 = 14 + u * 1.7
    def ppl(g, v): z = v.z + 5.2; x, y = v.P(0, 0, z); duo51(g, x + 14 * math.sin(t * 1.7), y, 1.62 * v.k(z), t, .62, moods=('work', 'work'))
    with push(c, u, d, 1.0, 1.16, 540, 900, 540, 860): deck_ahead(c, t, u, z0, .17, ppl); dash51(c, t, .05 * math.sin(t * 2.3)); frame51(c)
    shh(c, t, u - .1, ((250, 620), (830, 600)), 78)
def s_one51(c, t, u, d):
    """The whole thing, seen from the river."""
    cam = 300 + 250 * u
    def ice(g): side51(g, 420, 1196, 440, 'hatch', 'y', t, .92, him=dict(mood='shock', look=(.8, .2)), beams=.9); duo51(g, 820, 1200, 300, t, .60); glide51(g, 128, 1200, 330, t, 1, mood='calm', arm=(.20, .02), look=(.8, 0))
    with push(c, u, d, 1.0, 1.05, 540, 900): sideb51(c, t, cam, 'night', 1196, over=ice)
def s_window51(c, t, u, d):
    """The glass goes down, and there he is."""
    k = ease(ramp(u, on(window, 1), on(window, 3) + .30)); lit = .92; ink = mink(lit); c.set_source_rgb(*mt(YEL, lit)); c.paint(); c.rectangle(-20, 1180, 1120, 800); fillc(c, mix(mt(YEL, lit), INK, .30)); line(c, [(-20, 1178), (1100, 1178)], 12, INK); rr(c, 760, 1420, 230, 60, 30); fs48(c, '2A2F3E', 14); W_ = lambda: path(c, ('M', 90, 1080), ('L', 170, 470), ('C', 180, 420, 210, 400, 260, 398), ('L', 760, 398), ('C', 830, 400, 870, 430, 900, 480), ('L', 1010, 1080), 'Z'); W_(); fs48(c, '141A3E', 26); c.save(); W_(); c.clip()
    bust(c, 530, 800, 172, t, hands=(None, None), mood='scared' if u > .5 else 'calm', look=(.9, .1), pack=False, tilt=.05 * k); g = 398 + 700 * k; c.rectangle(0, g, 1100, 800); fillc(c, '8FB4F0', .38); line(c, [(60, g), (1040, g)], 12, rgb('E8F4FF')); poly(c, [(300, g), (400, g), (300, 1100), (200, 1100)]); fillc(c, (1, 1, 1), .22); c.restore(); W_(); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke()
    line(c, [(-20, 372), (1100, 372)], 30, INK); soundword(c, 'WHRRR', 540, 1000, 74, PAPER, u - on(window, 1), .9, 0, 40, 0)
    R = random.Random(2); [(c.new_path(), c.arc((R.uniform(0, 1400) - t * R.uniform(300, 700)) % 1300 - 100, R.uniform(330, 1500), R.uniform(3, 7), 0, 7), fillc(c, (1, 1, 1), .7)) for _ in range(26)]
def ice_bg(c, t, x=0.0, tod='night'): v = Street49(z=8, y=1.8, x=x, f=900, hx=540, hy=880); bridge51(c, v, t, tod, moon_=(870, 420) if tod == 'night' else None, rings=.12)
def s_lady51(c, t, u, d):
    """She has been doing this for sixty years."""
    a = lady.t0 - START['s_lady51']; tk = talk_amt(lady, t); j = 7 * math.sin(t * 70) * (tk > .2)
    with push(c, u, d, 1.0, 1.16, 540, 760, 540, 780): ice_bg(c, t, .6 * math.sin(t * .9)); skip51(c, 540 + j, 760 + 8 * math.sin(t * 3), 206, t, (0, .1), 'yell' if u > a - .04 else 'stern', max(tk, .30 if u > a and u < a + 1.3 else 0), tilt=.04 * math.sin(t * 5), hands=((-1.02, 1.02), (1.02, 1.02)), bends=(-1, 1))
    if u > a + .55: k = pop(u, a + .60, .16); [line(c, [(540 + m * (330 + 30 * math.sin(t * 30)), 620 + 70 * i), (540 + m * (330 + 92 * k), 600 + 84 * i)], 15, SUN) for m in (-1, 1) for i in (-1, 0, 1)]
# ---------------- a light at the far end ----------------
def s_far51(c, t, u, d):
    k = ease(u / d); z0 = lerp(27, 47, k)
    def ppl(g, v): x, y = v.P(0, 0, TEE51); bare51(g, x, y, 1.9 * v.k(TEE51), t); z = v.z + 4.6; x, y = v.P(0, 0, z); duo51(g, x, y + 40, 1.45 * v.k(z), t, .82)
    deck_ahead(c, t, u, z0, .20, ppl, hy=720); dash51(c, t, .04 * math.sin(t * 2.1)); frame51(c)
def s_feet51(c, t, u, d):
    with push(c, u, d, 1.12, 1.0, 540, 900): ice_floor(c, t); spot49(c, 540, 700, 700, 700, rgb('FF9A2E'), .75); barefeet48(c, 540, 1130, 92, t); lamp46(c, 838, 1000, 300, t); armdark48(c, [(700, 250), (800, 470), (836, 690)], 74, 1); bow(c, 838, 742, 84, t, .6)
def ice_floor(c, t, y=820, tod='night', rings=0.0, x=540):
    """Ice, close to the ground."""
    T = TOD51[tod]; c.set_source_surface(_back51_(tod), -210, y - 1180); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint(); c.rectangle(-300, y, 1700, 1400); lgrad(c, 0, y, 0, y + 640, ((0, T['ice'][0], 1), (.45, T['ice'][1], 1), (1, T['ice'][2], 1))); c.fill()
    if rings > .01: c.save(); c.rectangle(-300, y, 1700, 1400); c.clip(); [(oval(c, x, y + 330, w, w * .30), fillc(c, col, rings)) for w, col in ((1500, '2E6BD8'), (980, 'F6FAFF'), (500, 'E2364A'), (160, 'F6FAFF'))]; c.restore()
    R = random.Random(7); [line(c, [(xx, yy), (xx + R.uniform(60, 280), yy)], R.uniform(3, 7), (1, 1, 1), R.uniform(.10, .40)) for xx, yy in [(R.uniform(-60, 1080), R.uniform(y + 20, y + 620)) for _ in range(24)]]
from assets_curl import _back51 as _back51_
def s_there51(c, t, u, d):
    """So that is where he steers."""
    def spark(g): [spot49(g, 540 + (m * .36) * 140 * 1.4 + 6, 800 - 14 * 1.4, 26, 34, rgb('FFC25A'), .95) for m in (-1, 1)]
    cab(c, t, 'calm', (0, -.1), .10 * math.sin(u * 2.4), k=u / d, z0=1.30, z1=1.46, after=spark)
# ---------------- slower ----------------
def s_slows51(c, t, u, d):
    cam = 1300 + 330 * u - 74 * u * u
    def ice(g): side51(g, 330, 1196, 480, 'hatch', 'y', t, .92, him=dict(mood='scared', look=(.8, .1)), beams=.9); duo51(g, 800, 1200, 350, t * 1.15, .60)
    with push(c, u, d, 1.0, 1.06, 640, 1000, 600, 960): sideb51(c, t, cam, 'night', 1196, over=ice, rings=.10)
def s_hurry51(c, t, u, d):
    a = on(stop, 5) - .1; j = 6 * math.sin(t * 64)
    with push(c, u, d, 1.06, 1.18, 540, 760, 540, 800): ice_bg(c, t, .3); skip51(c, 540 + j * .6, 790, 200, t, (.2, 0), 'yell', .8 + .2 * math.sin(t * 21), hands=((-.72, .80), (.72, .80)), bends=(-1, 1), tilt=.05 * math.sin(t * 7))
    z = stop.words[5][2] + .06 - START['s_hurry51']; [text(c, w, 540 + j, y, 150 * k, rgb('FF9AB0'), stroke=26 * k) for w, y, k in (('HARD!' if u < z else 'HURRY', 480, pop(u, -.06, .14) if u < z else pop(u, z, .12)), ('HARD!', 1170, pop(u, z + .24, .12))) if k > .05]
def s_inch51(c, t, u, d):
    """The whole film goes toward this."""
    e = INCH - START['s_inch51']; k = ramp(u, 0, e); bx = lerp(-250, 604, 1 - (1 - k) ** 2.2); a = on(stop, 9) - .02; q = ease(ramp(u, a, a + .30)); Y = 1130
    with push(c, u, d, 1.0, 1.24, 700, 1040, 620, 960):
        ice_floor(c, t, 830, rings=.09, x=760); spot49(c, 830, 640, 620, 620, rgb('FF9A2E'), .60)
        for m in (1, -1):      # the car, once and upside down
            c.save()
            if m < 0: c.rectangle(-300, Y + 8, 1700, 900); c.clip(); c.push_group(); c.translate(0, 2 * Y + 8); c.scale(1, -1)
            path(c, ('M', -900, Y - 640), ('C', bx - 500, Y - 650, bx - 190, Y - 560, bx - 40, Y - 420), ('C', bx - 6, Y - 380, bx, Y - 330, bx - 4, Y - 120), ('L', -900, Y - 100), 'Z'); fs48(c, mt(YEL, .92), 20); rr(c, bx - 640, Y - 250, 660, 92, 34); fs48(c, 'D3D0E0', 18); rr(c, bx - 150, Y - 410, 128, 110, 30); fs48(c, 'FFF6D8', 16); wx = bx - 430; c.new_path(); c.arc(wx, Y - 118, 136, 0, 7); fs48(c, '1C2036', 18); c.save(); c.translate(wx, Y - 118); c.rotate((bx + 250) / 130); c.new_path(); c.arc(0, 0, 74, 0, 7); fs48(c, 'C2CBD8', 14); [line(c, [(0, 0), (62 * math.cos(b), 62 * math.sin(b))], 16, rgb('6E78A4')) for b in [i * 2 * math.pi / 5 for i in range(5)]]; c.restore()
            if m < 0: c.pop_group_to_source(); c.paint_with_alpha(.36)
            c.restore()
        spot49(c, bx - 70, Y - 355, 330, 330, rgb('FFF1C0'), .85); fx = 706; K, G = (.05, .07, .19), rgb('FFE2A0')
        [toes51(c, fx + 62 * i, Y - 4 - 14 * i, 78, .95, 0 if u < e + .9 else (u - e - .9)) for i in (1, 0)]; path(c, ('M', fx + 100, Y - 1200), ('C', fx + 96, Y - 700, fx + 74, Y - 330, fx + 62, Y - 142), ('C', fx + 140, Y - 112, fx + 300, Y - 112, fx + 450, Y - 142), ('L', fx + 470, Y - 1200), 'Z'); fs48(c, K, 15, G); line(c, [(fx + 220, Y - 1200), (fx + 210, Y - 130)], 9, G, .5); lamp46(c, fx + 30, Y - 430, 190, t); bow(c, fx + 30, Y - 602, 54, t, .6)
        if q > .02:      # one inch
            x0, x1 = bx + 22, fx - 6; [line(c, [(x_, ya), (x_, lerp(ya, Y + 6, q))], w, col) for x_, ya in ((x0, Y - 262), (x1, Y - 262)) for w, col in ((20, INK), (9, SUN))]; [line(c, [(x0 + 10, Y - 226), (x1 - 10, Y - 226)], w, col, q) for w, col in ((17, INK), (7, SUN))]; text(c, '1 INCH', (x0 + x1) / 2 - 10, Y - 300, 92 * out_back(q), SUN, stroke=17)
    [soundword(c, 'SHH', x, 1010, 60, PAPER, u - .1 - .5 * i, .5, 20, -20, .1) for i, x in enumerate((880, 960, 860)) if .1 + .5 * i < e - .3]
# ---------------- the next one ----------------
def s_belt51(c, t, u, d):
    a, b, g = on(stay, 4), on(stay, 6) - .02, on(stay, 8) - .04; hz = 1.0 if u > g and (u - g) % .5 < .27 else 0.0
    def extra(q): [(rr(q, 100, y - 50, tw(w, 56) + 156, 100, 50), fs48(q, (.10, .13, .34), 9, PAPER), tick_(q, 158, y, 36, u - z), text(q, w, 218, y + 20, 56, PAPER, align='l')) for w, y, z in (('IN THE CAR', 424, a), ('BELT ON', 540, b), ('HAZARDS ON', 656, g)) if u > z - .06]
    with push(c, u, d, 1.0, 1.05, 540, 1000):
        v = Street49(z=TEE51 - 8.6, y=2.9, x=0, f=1000, hx=540, hy=640); bridge51(c, v, t, 'night', rings=.15, end=0, moon_=(900, 420)); x, y = v.P(1.35, 0, TEE51 - 2.2); s_ = 2.45 * v.k(TEE51 - 2.2); broom51(c, x + s_ * .66, y - 6, s_ * .80, -.20, .95, 1, t); spot49(c, x + s_ * .60, y - s_ * .4, 190, 190, rgb('FFB24A'), .40); tail51(c, x, y, s_, 'y', t, .92, him=True, haz=hz, look=1.0 if u > .4 else 0)
    extra(c)
def s_next51(c, t, u, d):
    """Sideways, and with the same handle."""
    k = u / d; v = Street49(z=0, y=1.9, x=0, f=950, hx=540, hy=760); sg = lambda Z: Street49(z=0, y=1.9, x=0, f=950, hx=540, hy=760)
    with push(c, u, d, 1.0, 1.05, 540, 900):
        bridge51(c, v, t, 'night', rings=.13, end=0, moon_=(200, 420)); Z = lerp(14.0, 6.2, k ** .9); x, y = v.P(lerp(1.6, -.4, k), 0, Z); front51(c, x, y, 1.95 * v.k(Z), 'r', t, .95, 1.0, .05 * math.sin(t * 5), seed=12, mood='shock', look=(0, .2), sx=lerp(.78, 1.0, k)); z = max(2.9, Z - 3.6); x, y = v.P(lerp(1.4, -.1, k), 0, z); duo51(c, x, y + 26, min(1.5 * v.k(z), 420), t, .78, who=('walt', 'june'))
def s_all51(c, t, u, d):
    """One after the other, and everybody turns a little on the way."""
    N = STONES51[:6]; T_ = [-9, on(all_, 2) - .30, on(all_, 6) - .30, on(all_, 8) - .10, on(all_, 9) + .12, on(all_, 9) + .46]
    with push(c, u, d, 1.12, 1.0, 540, 830, 540, 830):
        deck51(c, t, 'night', rings=.075)
        for (x, y, r, col), z in zip(N, T_):
            k = 1.0 if z < 0 else ramp(u, z, z + .62); q = 1 - (1 - k) ** 2.4
            if k > 0: X = x + (540 + 120 * math.sin(x) - x) * (1 - q); top51(c, X, y + 1250 * (1 - q), CAR_Y51 * .9, r + 2.4 * (1 - q), col, .88, beams=.55 * (1 - .6 * q), haz=1.0 if (k >= 1 and (u * 2.1 + x) % 1 < .5) else 0)
def s_scratch51(c, t, u, d):
    """What one does in the night when nobody may get out: two cars window to window, and one inch between them."""
    k = ease(ramp(u, .30, .85)); G = 1186; S_ = 540; xa, xb = 246, 834
    with push(c, u, d, 1.0, 1.08, 540, 900, 540, 880):
        v = Street49(z=14, y=2.0, x=0, f=900, hx=540, hy=770); bridge51(c, v, t, 'night', rings=.10, end=0, moon_=(540, 430)); hz = 1.0 if u % .56 < .30 else 0.0
        front51(c, xa, G, S_, 'r', t, .94, .35, haz=hz, seed=12, him=lambda g, x, y, r: None); tail51(c, xb, G, S_, 'y', t, .94, haz=1 - hz, him=False, seed=200)
        for m, x, col in ((1, 436, '8A5AA0'), (-1, 644, None)):      # they lean out
            C_ = rgb(col) if col else TEAL; X, Y = x, 806 + 5 * math.sin(t * 3 + m); path(c, ('M', X - m * 150, 905), ('C', X - m * 110, 840, X - m * 60, 850, X + m * 30, 880), ('L', X + m * 34, 930), ('L', X - m * 150, 950), 'Z'); fs48(c, C_, 13)
            if col: face26(c, X, Y, 74, 12, False, 'happy', (.8, .4), 1.0)
            else: head(c, X, Y, 74, 'happy', (-.8, .4), -.05, halo=False)
        tx, ty = lerp(500, 582, k), 1010 - 26 * math.sin(math.pi * k); thermos51(c, tx, ty + 20, 150, .12 * math.sin(t * 4), t)
        for m, x, col, mit in ((1, 380, '8A5AA0', '3E8E5C'), (-1, 700, None, EMBER)): C_ = rgb(col) if col else TEAL; A_ = [(x, 900), (x + m * 46, 990), (tx - m * 26, ty + 6)]; line(c, A_, 74, INK); line(c, A_, 48, C_); c.new_path(); c.arc(*A_[-1], 32, 0, 7); fs48(c, mit, 12)
        q = pop(u, .55, .2); text(c, '1 INCH', 540, 1168, 62 * q, SUN, stroke=13) if q > .05 else None
def folkbust(c, x, y, r, sd, t, mood, look): R = random.Random(sd); path(c, ('M', x - r * 1.4, y + r * 6), ('C', x - r * 1.4, y + r * 1.7, x - r, y + r * 1.15, x, y + r * 1.05), ('C', x + r, y + r * 1.15, x + r * 1.4, y + r * 1.7, x + r * 1.4, y + r * 6), 'Z'); fs48(c, ('5A6EB8', '8A5AA0', '3E8A7A')[sd % 3], r * .12); face26(c, x, y, r, sd, False, mood, look, 1.0)
def thermos51(c, x, y, s, rot, t): c.save(); c.translate(x, y); c.rotate(rot); rr(c, -s * .22, -s * .62, s * .44, s * 1.0, s * .10); fs48(c, '3E8E5C', s * .09); rr(c, -s * .20, -s * .86, s * .40, s * .28, s * .07); fs48(c, 'E8ECF6', s * .09); rr(c, -s * .22, -s * .22, s * .44, s * .16, 2); fillc(c, 'F4E3C0'); c.restore(); [(c.new_path(), c.arc(x + 12 * math.sin(t * 3 + i), y - s * 1.0 - 34 * ((t * .9 + i * .33) % 1) * 1.6, 10 + 12 * ((t * .9 + i * .33) % 1), 0, 7), fillc(c, (1, 1, 1), .45 * (1 - (t * .9 + i * .33) % 1))) for i in range(3)]
# ---------------- morning ----------------
def s_under51(c, t, u, d):
    """Something shines up at him from below."""
    a = on(sun, 1); k = ease(ramp(u, a - .1, a + .8)); lean = ease(ramp(u, on(sun, 3) - .25, on(sun, 3) + .20)); Y = 830; S_ = 1240; X0, G = 470, 1120; sill = G - .335 * S_
    with push(c, u, d, 1.0, 1.08, 560, 900):
        ice_floor(c, t, Y); fade(c, k, lambda g: ice_floor(g, t, Y, 'sun', .95 * ramp(u, a, a + 1.0), 470)); lit = lerp(.75, 1, k); side51(c, X0, G, S_, 'hatch', 'y', t, lit, who=lambda g, i, b: None, inside=.25 * (1 - k)); x, y, r = 556 + 44 * lean, sill - 92 + 96 * lean, 104; sh = 'shock' if u > on(sun, 6) - .1 else 'tired'
        T_ = [(X0 + .02 * S_, sill - 44), (x - 14, y + 34)]; line(c, T_, 178, INK); line(c, T_, 150, TEAL); c.save(); c.rectangle(-300, sill, 1700, 260); c.clip(); c.rectangle(X0 - .13 * S_, sill, .30 * S_, 158); fillc(c, mt(YEL, lit)); c.restore(); line(c, [(X0 - .125 * S_, sill + 2), (X0 + .165 * S_, sill + 2)], 16, mink(lit)); line(c, [(X0 - .124 * S_, sill), (X0 - .124 * S_, sill + 200)], 11, mink(lit), .8); rr(c, X0 - .098 * S_, sill + 60, .046 * S_, 17, 8); fillc(c, mink(lit))
        for hx in (x - 176, x + 150): A_ = [(lerp(x, hx, .55), sill - 10), (hx, sill - 2), (hx, sill + 34)]; line(c, A_, 58, INK); line(c, A_, 36, TEAL); oval(c, hx, sill + 40, 32, 26); fs48(c, EMBER, 11)
        head(c, x, y, r, sh, (.05, 1.0) if lean > .3 else (.5, 0), .16 * lean, sun=k, halo=False)
        for i in range(5): xx = 120 + 210 * i; a_ = k * (.35 + .25 * math.sin(t * 2 + i)); poly(c, [(xx - 60, 1200), (xx + 60, 1200), (xx + 100, 760), (xx - 100, 760)]); fillc(c, ('8FC0FF', 'FFFFFF', 'FF9AA8', 'FFFFFF', '8FC0FF')[i], .13 * a_)
def club_top(c, t, k=1.0):
    """The people from the night, as one sees them from above: hats and brooms."""
    for i, (x, y, hat, r) in enumerate(((232, 596, 'C8342E', 2.9), (862, 742, 'E8643C', .1), (872, 1058, '5E6A8E', .75), (212, 1092, 'E8B23C', 2.2), (868, 520, 'C43C30', -.35))):
        c.save(); c.translate(x, y); c.rotate(r + .06 * math.sin(t * 3 + i)); line(c, [(30, -8), (120, -52)], 17, INK); line(c, [(30, -8), (120, -52)], 8, rgb('C98A52')); path(c, ('M', 112, -66), ('L', 158, -92), ('L', 176, -56), ('L', 124, -38), 'Z'); fs48(c, 'F2CF6A', 8); oval(c, 0, 6, 54, 38); fs48(c, ('F6E8CC', '3E8E5C', 'D89030', '7A58B0', 'C43C30')[i], 9); c.new_path(); c.arc(0, 0, 32, 0, 7); fs48(c, hat, 9); c.new_path(); c.arc(0, 0, 10, 0, 7); fs48(c, 'FFE9B8', 5); c.restore()
def s_rings51(c, t, u, d):
    """That is what the handles are for."""
    k = ease(ramp(u, .10, .95)); z = lerp(3.6, 1.0, k); rot = lerp(-.5, 0, k)
    with view(c, z, 540, 800, 540, lerp(800, 830, k), rot): deck51(c, t, 'sun', rings=1); [top51(c, x, y, CAR_Y51 * .9, r, col, 1) for x, y, r, col in STONES51]; club_top(c, t); (c.save(), c.translate(540 + 62, 800 - 60), c.restore())
    score51(c, 596, 432, 268, 2, 3 if u < .98 else 6, 1.0, t, pop(u, .62, .24))
def s_aiming51(c, t, u, d):
    """Not one of them is sorry."""
    a = on(aim, 6); w = ramp(u, a + .02, a + .10) * (1 - ramp(u, a + .42, a + .52))
    with push(c, u, d, 1.0, 1.10, 540, 780, 540, 790):
        v = Street49(z=6, y=1.8, x=0, f=900, hx=540, hy=760); bridge51(c, v, t, 'sun', rings=.9, end=0, moon_=None, lamps=0)
        for wh, x, y, r, m in (('walt', 176, 640, 100, 1), ('june', 908, 634, 96, -1)): skip51(c, x, y, r, t, (0, 0), 'happy', lit=1, who=wh); broom51(c, x - m * 150, y + 300, 560, -.12 * m)
        for wh, x, y, r, m in (('earl', 268, 860, 132, 1), ('dot', 822, 866, 128, -1)): skip51(c, x, y + 4 * math.sin(t * 5 + x), r, t, (0, 0), 'happy' if u > a else 'proud', lit=1, who=wh); broom51(c, x - m * 206, y + 420, 740, -.10 * m)
        x, y, r = 540, 800, 178; skip51(c, x, y, r, t, (0, 0), 'proud', lit=1, hands=((-1.25, 1.55), (1.25, 1.55)), bends=(-1, 1), tilt=.05 * math.sin(t * 2) - .06 * w); (c.save(), c.new_path(), c.arc(x + r * .38, y + r * .03, r * .24, 0, 7), fillc(c, CLUB51['edna']['skin']), line(c, [(x + r * .22, y + r * .08), (x + r * .54, y + r * .02)], r * .09, INK), c.new_path(), c.arc(x + r * .38, y + r * .03, r * .275, 0, 7), c.set_source_rgb(*INK), c.set_line_width(r * .062), c.stroke(), c.restore()) if w > .5 else None
def cloak51(c, x, y, r, k):
    """The blanket falls around his shoulders."""
    dy = -420 * (1 - k)
    for m in (-1, 1):
        shp = lambda: path(c, ('M', x + m * r * 1.95, y + r * 9 + dy), ('C', x + m * r * 1.95, y + r * 1.9 + dy, x + m * r * 1.35, y + r * 1.10 + dy, x + m * r * .66, y + r * 1.02 + dy), ('L', x + m * r * .20, y + r * 9 + dy), 'Z'); plaid51(c, shp, 'D8483E', '6A1C2C', r * .50, r * .115, 1.0, (x - r * 2, y + r + dy, x + r * 2, y + r * 9 + dy))
def s_list51(c, t, u, d):
    """This list is real, and so is the broom on it."""
    W3 = [on(list_, 14) - .06, on(list_, 16) - .06, on(list_, 18) - .06]; k = [ramp(u, z, z + .34) for z in W3]; q = ease(ramp(u, 0, .26)); hl = max([-1] + [i for i, z in enumerate(W3) if u > z]); g_ = on(list_, 2) + .10; h0, h1 = on(list_, 7) - .1, on(list_, 11) - .05; b = u > W3[2]; z = W3[2] + .42
    with push(c, u, d, 1.0, 1.05, 540, 800):
        v = Street49(z=6, y=1.8, x=0, f=900, hx=540, hy=700); bridge51(c, v, t, 'sun', rings=.9, end=0, moon_=None, lamps=0); c.rectangle(-40, -40, 1160, 2000); fillc(c, 'FFF1DC', .16); x, y, r = 838, 800 + 10 * (1 - q), 130
        s1, s2, s3 = (ease(ramp(u, z_, z_ + .16)) for z_ in W3); [shovel51(c, 1000, 890 - 900 * (1 - s1), 500, .03)] if s1 > .01 else None
        lk = (-.95, .15) if u < W3[0] else (.9, .1) if u < W3[1] - .05 else (0, .9) if u < W3[2] else (-.95, -.1) if u < z else (0, 0); bust(c, x, y, r, t, hands=(None, None), mood='happy' if u < g_ else 'calm' if u < W3[2] else 'shock' if u < z else 'smug', look=lk, pack=False, sun=1, blink=1.0 if .02 < u - W3[1] < .14 or .0 < (u + .7) % 2.3 < .10 else 0, tilt=.04 * math.sin(t * 2)); cloak51(c, x, y, r, s2) if s2 > .01 else None
        if s1 > .01: A_ = [(x + r * 1.0, y + r * 1.9), (x + r * 1.28, y + r * 2.45), (1000, 990)]; line(c, A_, 66, INK); line(c, A_, 42, TEAL); c.new_path(); c.arc(*A_[-1], 34, 0, 7); fs48(c, EMBER, 12)
        if s3 > .01: broom51(c, 662, 1212 - 900 * (1 - s3), 640, -.02); A_ = [(x - r * 1.0, y + r * 1.9), (x - r * 1.25, y + r * 2.5), (664, 990)]; line(c, A_, 66, INK); line(c, A_, 42, TEAL); c.new_path(); c.arc(*A_[-1], 34, 0, 7); fs48(c, EMBER, 12)
        list51(c, 338 - 900 * (1 - q), 772 + 7 * hit(u, g_, 12, 40), 536, k, hl, t, -.03, (ramp(u, h0, h1 - .1), ramp(u, h1, h1 + .3)), u - g_)
        m = ease(ramp(u, z, z + .22))
        if m > .01: [old51(c, x_, lerp(2100, y_, m), r_, w, t, (lx, -.4), 'happy' if w != 'edna' else 'proud', tilt=tl + .05 * math.sin(t * 6 + x_)) for w, x_, y_, r_, lx, tl in (('earl', 200, 1640, 122, .5, .1), ('dot', 880, 1650, 118, -.5, -.1), ('edna', 540, 1600, 140, .3, 0))]
def s_last51(c, t, u, d):
    """The first picture. Only, now one of the brooms is his."""
    a = end.t1 - START['s_last51'] + .10; b = TOTAL - START['s_last51']; lk = ease(ramp(u, a - .1, a + .25)); g = ease(ramp(u, a - .1, b - .1)); go = ease(ramp(u, a + .35, a + .65))
    with push(c, u, d, 1.10, 1.0, 420, 960, 440, 960):
        v = first51(c, t, brooms=2, lights=g); x2, y2 = v.P(3.05, 0, -1.2); glide51(c, x2, y2 + 4, 1.62 * v.k(-1.2), t, -1, mood='proud', arm=(.10, .22), broom=False, look=(.6, .1)); [sweep51(c, *v.P(X, 0, 1.6)[:2], 1.6 * v.k(1.6), w, t * 3, f, .8, 'happy' if w == 'dot' else 'calm', t, hard=.2) for X, w, f in ((-1.2, 'earl', 1), (1.3, 'dot', -1))]
        x, y = v.P(-.62, 0, -4.8); s = 1.72 * v.k(-4.8); hero(c, x, y + 6, s * 1.18, hands=((.10, .02), (.24, .06)), facing=1, mood='smug' if u < a + .1 else 'calm', look=(lerp(.7, .1, lk), lerp(-.1, .6, lk)), lean=.10 * go); broom51(c, x + s * .30 + 16 * math.sin(t * 9) * go, y + 10, s * .98, .09 - .10 * go, .97); lit_ = g; spot49(c, x, y - s * .8, 300, 300, rgb('FFF1C0'), .25 * lit_)
        spot49(c, 560, 1700, 1100, 620, rgb('FFF1C0'), .60 * g)
SHOTS = [(0, s_road51), (hook.at(4) - .10, s_tire51), (hook.at(7) - .08, s_water51), (hook.at(10) - .10, s_brake51), (title.t0 - .10, s_title51),
         (bridge.t0 - .11, s_cut51), (bridge.at(9) - .10, s_slow51), (bridge.at(18) - .10, s_late51),
         (slide.t0 - .12, s_gas51), (slide.at(5) - .10, s_steer51), (slide.at(15) - .10, s_slide51), (sweep.t0 - .13, s_hear51),
         (who_.t0 - .12, s_brooms51), (who_.at(10) - .10, s_one51), (window.t0 - .11, s_window51), (lady.t0 - .15, s_lady51),
         (light.t0 - .12, s_far51), (light.at(11) - .12, s_feet51), (light.at(12) - .10, s_there51),
         (stop.t0 - .12, s_slows51), (stop.at(4) - .08, s_hurry51), (stop.at(6) - .06, s_inch51),
         (stay.t0 - .14, s_belt51), (stay.at(9) - .10, s_next51), (all_.t0 - .08, s_all51), (all_.at(10) - .10, s_scratch51),
         (sun.t0 - .22, s_under51), (aim.t0 - .18, s_rings51), (aim.at(4) - .10, s_aiming51), (list_.t0 - .18, s_list51), (end.t0 - .20, s_last51)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]; [ch.__setitem__('t1', q) for ch in CH for q in STARTS if ch['words'][-1][2] - .02 < q < ch['t1']]
NOCLOCK = {'s_title51', 's_cut51', 's_slow51', 's_brake51', 's_gas51', 's_list51'}
AGAIN = {'s_last51': 72}
def draw(c, t):
    c.set_source_rgb(*rgb('10143A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; u = t - STARTS[i]
    c.save(); f(c, t, u, STARTS[i + 1] - STARTS[i]); c.restore()
    if nm in AGAIN: night_clock(c, AGAIN[nm], M0, M1)
    elif nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm == 's_rings51' else 0)
    night_tag(c, NIGHT); draw_caption(c, CH, t, CAP_Y); follow_button(c, t - TOTAL + .95, y=1296) if t > TOTAL - .95 else None
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep51_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]; [print(round(ch['t0'], 2), ch['key'], [w[0] for w in ch['words']]) for ch in CH]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
