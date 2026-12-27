"""Long 6, part b: night one. The storm, a car he knows, and somebody has to go and turn it on; then the whiteout, and all the nights he almost didn't make it."""
from L6_base import *
from L6_a import *
import nightwalk as NW
from nightwalk import flats6, phonenight6, bridgenight6, trucknight6, bednight6, POLES6
from raftkit import rope as rope3, plainboat
import assets_tent as TE, assets_poles as PO

def blink6(t): return 1.0 if (t * 1.5) % 1 < .55 else .10
def stormbeach6(c, t, x=1180, y=960, s=900, lamp=.9, who=None, wind=1.0, swans=True, chair=True, lan=1, snow_=True, hz=400, flap=1.0, tie=0.0, wob=None):
    """The same beach, and now the sky is in it."""
    lake6(c, t, 'storm6', hz=hz, seed=3, cover=.55); shore6(c, 'storm6', 830, 40, 4)
    with light_('storm6', .80):
        if swans: [swan6(c, 150 + 128 * i, 850 + 4 * math.sin(i * 2.1), 190, min(7, i + 1), t, None, 1.0, tilt=.03 * math.sin(t * 2 + i), bury=.6) for i in range(5)]
        if chair: chair6(c, 420, 930, 440)
        stand6(c, x, y, s, t, who, lamp, lan=lan, snow_=1.0, flap=flap, tie=tie, wob=(.02 * math.sin(t * 5) if wob is None else wob))
    if snow_: bliz6(c, t, 1.0, wind, .16)

def s_stormcard(c, t, u, d):
    """The board with the last number, until the wind takes it."""
    off = CS[1] + 2.15; k = clamp((t - off) / .5); q = ease(k); sw = .06 * math.sin(t * 5.2) * (1 + 1.5 * clamp(u / 2)); wall6(c, t, 'storm6', .72, 40, 1.0)
    with light_('storm6', .84): c.save(); c.translate(960 - 2300 * q * k, 120 - 700 * q * k); c.rotate(sw - 1.6 * q); countsign6(c, 0, 430, 760, 1, u, t, 0, None, None, 1.0, clamp(u / .26), ph=.10 * math.sin(t * 7)); c.restore()
    gust6(c, t, .5 + .5 * clamp(u / 2), 3, 16); bliz6(c, t, .8, 1.2, .10); vignette(c, .45)
def tags6(c, t, rows, x=1470, y=250, dy=128):
    for i, (a, w) in enumerate(rows):
        k = pop(t, a, .25)
        if k > .02: c.save(); c.translate(x, y + dy * i); c.scale(k, k); wd = tw(w, 52) + 150; rr(c, -wd / 2, -50, wd, 100, 50); c.set_source_rgba(*INK, .86); c.fill(); c.new_path(); c.arc(-wd / 2 + 52, 0, 30, 0, 7); fillc(c, '39C46D'); line(c, [(-wd / 2 + 38, 1), (-wd / 2 + 48, 13), (-wd / 2 + 68, -12)], 9, PAPER); text(c, w, 40, 19, 52, PAPER); c.restore()
def s_storm(c, t, u, d):
    """What one calls a blizzard, checked off."""
    fly = (t - S0('n1b') - .35) / .8
    with Look(c, 960 + 5 * noise(t * 3), 540, cam(u, d, 1.0, 1.05)):
        stormbeach6(c, t, 1120, 960, 820, who=counterhim(t, (-.4, -.3), 'scared'))
        if 0 < fly < 1.6: c.save(); c.translate(lerp(640, -500, fly), 640 - 420 * fly); c.rotate(-3.4 * fly); [(c.new_path(), c.move_to(0, -170), c.curve_to(-230 + 115 * i, -150, -290 + 116 * i, -60, -290 + 116 * i, 0), c.line_to(-174 + 116 * i, 0), c.curve_to(-174 + 116 * i, -60, -115 + 115 * i, -150, 0, -170), c.close_path(), fill_stroke(c, mix(rgb('E8505B' if i % 2 == 0 else 'FFF6E9'), rgb('4A5A74'), .35), 11, INK)) for i in range(5)]; line(c, [(0, 0), (0, 250)], 16, INK); c.restore()
        gust6(c, t, .8, 4, 12)
    tags6(c, t, [(A('n1b', 2) - .05, '35 MPH WIND'), (A('n1b', 9) - .05, 'UNDER 1/4 MILE')], 1610, 250); vignette(c, .45)
def s_three(c, t, u, d):
    k = A('n1b', 27)
    with Look(c, 960, 540, cam(u, d, 1.10, 1.02)):
        stormbeach6(c, t, 700, 1010, 1120, who=counterhim(t, (.6, -.4) if t < k else (0, 0), 'scared'), swans=False, chair=False); gust6(c, t, .8, 4, 12)
    tags6(c, t, [(0, '35 MPH WIND'), (0, 'UNDER 1/4 MILE'), (A('n1b', 20) - .05, '3 HOURS OR MORE')], 1590, 250); (stamp(c, 'BLIZZARD', 1330, 690, 190, t - A('n1b', 28) + .05, SUN, -.06) if t > A('n1b', 28) - .05 else None); vignette(c, .45)
def s_closed(c, t, u, d):
    """The gate is down, and the plow sleeps."""
    f = 1.0 if (t * 2) % 1 < .5 else .15; k = ease((t - A('n1c', 3) + .1) / .5)
    with Look(c, 960 + 330 * k, 540, 1.0 + .10 * k):
        lake6(c, t, 'storm6', hz=420, cover=1.0, seed=8)
        with light_('storm6', .84):
            poly(c, [(620, 470), (760, 470), (1180, H + 20), (-60, H + 20)]); fillc(c, Q('8494AC'), .5); line(c, [(150, 760), (150, 1000)], 60, inkk()); line(c, [(150, 760), (150, 1000)], 34, Q('D8DEEA')); c.save(); c.translate(150, 770); c.rotate(-.02 + .01 * math.sin(t * 7)); rr(c, -60, -40, 1060, 80, 16); fill_stroke(c, Q('F4F0E6'), 15, inkk()); c.save(); rr(c, -60, -40, 1060, 80, 16); c.clip(); [(poly(c, [(x, -50), (x + 70, -50), (x + 20, 50), (x - 50, 50)]), fillc(c, Q('E8354A'))) for x in range(-40, 1060, 150)]; c.restore(); rr(c, 250, 50, 520, 190, 22); fill_stroke(c, Q('F4F0E6'), 14, inkk()); text(c, 'ROAD CLOSED', 510, 168, 74, Q('E8354A')); c.new_path(); c.arc(960, -62, 34, 0, 7); fill_stroke(c, mix(Q('A84A2E'), rgb('FF8A2E'), f), 12, inkk()); c.restore(); glow(c, 1110, 705, 260, rgb('FF8A2E'), .8 * f)
            poly(c, [(1300, 960), (1300, 470), (1610, 300), (1920, 470), (1920, 960)]); fill_stroke(c, Q('9A6A54'), 18, inkk()); poly(c, [(1250, 490), (1610, 280), (1970, 490), (1970, 440), (1610, 220), (1250, 440)]); fill_stroke(c, Q('F2F6FC'), 14, inkk()); c.rectangle(1370, 540, 480, 420); fillc(c, Q('2A2E4C')); plow_front(c, 1610, 950, 400, 0, 0, False); rr(c, 1440, 380, 340, 110, 16); fill_stroke(c, Q('FFF6E9'), 12, inkk()); text(c, 'BACK AT', 1610, 422, 38, Q('2B7FD0')); text(c, 'SUNRISE', 1610, 474, 52, Q('E8354A')); heap6(c, 1200, 2060, 962, 80, 44)
        bliz6(c, t, 1.0, 1.0, .14)
    vignette(c, .42)
def s_vanilla(c, t, u, d):
    """Blankets, and forty gallons. He is not going anywhere."""
    with Look(c, 960, 540, cam(u, d, 1.0, 1.05)):
        lake6(c, t, 'storm6', hz=330, seed=3, cover=.6); c.save(); c.rectangle(540, 40, 940, 440); c.clip(); bliz6(c, t, 1.0, 1.2, .2); c.restore(); rr_hole6(c, 560, 60, 900, 400, 26, '7A5A5E'); [line(c, [(x, 0), (x, H)], 6, rgb('5E4450'), .8) for x in list(range(60, 560, 120)) + list(range(1520, 1960, 120))]; glow(c, 960, 1100, 1100, SUN, .35)
        with light_('storm6', 1.0):
            rr(c, 540, 40, 940, 440, 34); c.set_source_rgb(*inkk()); c.set_line_width(26); c.stroke(); rr(c, 540, 40, 940, 440, 34); c.set_source_rgb(*rgb('F4E4CE')); c.set_line_width(11); c.stroke(); rr(c, 500, 470, 1020, 40, 14); fill_stroke(c, rgb('F4E4CE'), 12, inkk())
            for i, (x, y) in enumerate(((110, 760), (330, 760), (110, 562), (330, 562), (110, 364), (1600, 760), (1810, 760), (1600, 562), (1810, 562), (1810, 364))):
                q = pop(t, A('n1c', 16) - .1 + .05 * i, .22)
                if q > .02: c.save(); c.translate(x, y + 188); c.scale(q, q); rr(c, -100, -188, 200, 188, 22); fill_stroke(c, rgb('FFF6E9'), 13, inkk()); c.rectangle(-92, -126, 184, 70); fillc(c, rgb('F3C766')); text(c, 'VANILLA', 0, -75, 42, rgb('8A5A3A')); rr(c, -108, -204, 216, 34, 14); fill_stroke(c, rgb('E8505B'), 11, inkk()); c.restore()
            c.rectangle(-20, 948, W + 40, 240); fillc(c, rgb('8A6452')); line(c, [(-20, 948), (W + 20, 948)], 12, inkk())
            e = (t * .55) % 1; sp = math.sin(math.pi * min(1, e * 2)); bust(c, 960, 480, 140, t, hands=None, mood='happy' if t < A('n1c', 20) else 'smug', look=(0, .2), halo=False, talk=.6 * sp * (e < .5) if t < A('n1c', 20) else 0); poly(c, [(960 - 60, 620), (760, 700), (640, 1100), (1280, 1100), (1160, 700), (960 + 60, 620), (960, 660)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('E8505B'), 18, inkk()); [line(c, [(900 + 24 * i, 700 + 6 * abs(i)), (830 + 60 * i, 1100)], 9, rgb('FFF6E9'), .8) for i in range(-2, 7, 2)]; line(c, [(960, 660), (960, 1100)], 9, inkk())
            rr(c, 860, 800, 200, 170, 22); fill_stroke(c, rgb('FFF6E9'), 14, inkk()); c.rectangle(868, 860, 184, 62); fillc(c, rgb('F3C766')); text(c, 'VANILLA', 960, 905, 42, rgb('8A5A3A')); heap6(c, 872, 1048, 806, 50, 8, rgb('FFF6E0'), 10); hx, hy = 1085 - 60 * sp, 800 - 190 * sp; line(c, [(hx - 10, hy + 30), (hx - 90 * (1 - .3 * sp), hy + 8 - 26 * sp)], 16, inkk()); line(c, [(hx - 10, hy + 30), (hx - 90 * (1 - .3 * sp), hy + 8 - 26 * sp)], 7, rgb('D8DEEA')); c.new_path(); c.arc(hx, hy + 30, 36, 0, 7); fill_stroke(c, EMBER, 12, inkk())
    vignette(c, .42)
def stormview6(c, t, k=0.0, a=1.0):
    """The storm over the lake, and in it, far away, the car. k: how much one sees of it."""
    lake6(c, t, 'storm6', hz=470, seed=3, cover=.5, road=(1100, 2600)); h = blink6(t)
    if k > .01: glow(c, 960, 520, 420 * k, rgb('FF8A2E'), .55 * k * h); c.push_group(); (road6(c, 960, 590, 300, t, 'year6', hazard=h, bury=.3, cover=.9)); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(.85 * k)
    bliz6(c, t, 1.0, 1.0, .30 * a)
def s_nolight(c, t, u, d):
    dx = 60 * math.sin(t * 1.4)
    with Look(c, 960, 540, 1.15): lake6(c, t, 'storm6', hz=470, seed=3, px=200 + dx * 3, cover=.5); bliz6(c, t, 1.0, 1.0, .34)
    bino6(c); vignette(c, .3)
def s_acar(c, t, u, d):
    stormview6(c, t, ease((t - A('n1d', 8) - .1) / .5)); bino6(c); vignette(c, .3)
def s_overthere(c, t, u, d):
    """Closer: the lights blink, and there are presents in the back."""
    k = ease((t - A('n1e', 11) + .1) / .8); h = blink6(t)
    with Look(c, lerp(960, 760, k), lerp(560, 470, k), lerp(1.0, 1.75, k)):
        lake6(c, t, 'storm6', hz=430, seed=3, cover=.7, road=(1100, 2600)); glow(c, 960, 620, 900, rgb('7F8FE8'), .35); road6(c, 960, 800, 860, t, 'year6', hazard=h, bury=.32, cover=.9)
        c.save(); c.translate(960 - 430, 800); c.scale(.86, .86); poly(c, [(138, -322), (166, -424), (350, -434), (350, -322)]); c.clip(); gift(c, 170, -404, 92, rgb('39A96B'), SUN); gift(c, 262, -396, 90, rgb('E9E2F5'), rgb('F0283C')); c.restore(); bliz6(c, t, .9, 1.0, .10)
    bino6(c, 440); vignette(c, .3)
def s_youknow(c, t, u, d):
    """The glasses come down."""
    k = ease((t - S0('n1e') - 5.0) / .3)
    with Look(c, 960, 520, cam(u, d, 1.0, 1.10)):
        hy = lerp(0, 150, k); stormbeach6(c, t, 1236, 1585, 2300, who=counterhim(t, (.3, -.1), 'shock', hands=((lerp(-.55, -1.05, k), lerp(.25, 2.0, k)), (lerp(.55, 1.05, k), lerp(.25, 2.0, k))), over=lambda c: binoc6(c, 0, lerp(8, 146, k), 116)), swans=False, chair=False, lan=0, snow_=False); bliz6(c, t, .5, 1.0, .05, layers=(0, 1))
    vignette(c, .5)
def carback6(c, x, y, s, t, haz=0.0, plate='BRRR 47', snowy=1.0, k=1.0):
    """His car from behind. x, y: the ground under it; s: its width."""
    ink = inkk(); T_ = Q(TEAL); c.save(); c.translate(x, y); c.scale(s, s); lw = .020
    for j in (-1, 1): rr(c, j * .33 - .075, -.16, .15, .18, .04); fill_stroke(c, Q('23264A'), lw, ink)
    c.new_path(); c.move_to(-.47, -.10); c.curve_to(-.50, -.34, -.46, -.42, -.42, -.44); c.line_to(-.34, -.72); c.curve_to(-.31, -.78, .31, -.78, .34, -.72); c.line_to(.42, -.44); c.curve_to(.46, -.42, .50, -.34, .47, -.10); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, T_, lw, ink)
    poly(c, [(-.33, -.46), (-.28, -.69), (.28, -.69), (.33, -.46)]); fill_stroke(c, mix(rgb('1B2154'), T_, .12), lw, ink); c.save(); poly(c, [(-.33, -.46), (-.28, -.69), (.28, -.69), (.33, -.46)]); c.clip(); gift(c, -.26, -.60, .20, Q('39A96B'), Q(SUN)); gift(c, -.02, -.585, .19, Q('E9E2F5'), Q('F0283C'), bow=.02); c.restore()
    for j in (-1, 1): rr(c, j * .40 - .045, -.40, .09, .15, .025); fill_stroke(c, mix(Q('A02A40'), rgb('FF8A2E'), haz), lw, ink); (glow(c, j * .40, -.33, .34, rgb('FF8A2E'), .8 * haz) if haz > .05 else None)
    rr(c, -.18, -.37, .36, .13, .02); fill_stroke(c, Q(PAPER), lw * .8, ink); text(c, plate, 0, -.275, .085, Q(INK)); rr(c, -.49, -.19, .98, .09, .035); fill_stroke(c, mix(T_, ink, .45), lw, ink)
    if snowy: heap6(c, -.33, .33, -.75, .10 * snowy, 12, None, lw); heap6(c, -.48, .48, -.185, .035 * snowy, 13); heap6(c, -.62, .62, .03, .13 * snowy, 14)
    c.restore()
def s_parked(c, t, u, d):
    """Right behind him: the same car, asleep under the snow."""
    with Look(c, cam(u, d, 960, 990), 560, cam(u, d, 1.0, 1.10)):
        lake6(c, t, 'storm6', hz=380, seed=12, cover=1.0, trees=2.4)
        with light_('storm6', .84): c.save(); c.translate(0, 0); wx = 200; c.rectangle(-60, -60, 560, 1100); fill_stroke(c, Q('BFE8DC'), 20, inkk()); [line(c, [(x, -20), (x, 1040)], 6, Q('6FB8A6')) for x in range(40, 500, 100)]; heap6(c, -80, 620, 1046, 90, 15); c.restore(); carback6(c, 1080, 930, 820, t)
        bliz6(c, t, 1.0, 1.0, .12)
    vignette(c, .45)
def s_also(c, t, u, d):
    """Here, and there. The same number."""
    h = blink6(t); c.save(); c.rectangle(0, 0, 948, H); c.clip(); c.translate(-250, 0); lake6(c, t, 'storm6', hz=380, seed=12, cover=1.0, trees=2.4)
    with light_('storm6', .84): carback6(c, 720, 860, 640, t)
    c.restore(); c.save(); c.rectangle(972, 0, 948, H); c.clip(); c.translate(700, 0); lake6(c, t, 'year6', hz=380, seed=4, cover=1.0)
    with light_('year6', .80): carback6(c, 740, 860, 640, t, h)
    c.restore(); bliz6(c, t, 1.0, 1.0, .10); c.rectangle(945, 0, 30, H); fillc(c, INK); c.rectangle(954, 0, 12, H); fillc(c, PAPER)
    q = pop(t, A('n1e', 26) - .02)
    for x, w, k in ((474, 'HERE', 1), (1446, 'THERE', q)): (c.save(), c.translate(x, 210), c.scale(k, k), text(c, w, 0, 0, 120, PAPER, stroke=20), c.restore()) if k > .02 else None
    vignette(c, .4)
def screen911(c, t, conn, loc, pct='4%'):
    text(c, '9:47', -196, -452, 46, INK); text(c, pct, 176, -452, 46, rgb('F0283C')); text(c, 'CALLING' if t < conn else 'EMERGENCY', 0, -300, 58, rgb('6A72A8')); text(c, '911', 0, -110, 230 * (1 + .03 * math.sin(t * 9)), rgb('F0283C'))
    if t >= conn: [(rr(c, -168 + i * 27, -hh / 2 - 10, 15, hh, 7), fillc(c, TEAL)) for i in range(13) for hh in [14 + 62 * abs(math.sin(t * 13 + i * 1.3)) * (.4 + .6 * talk('p1', t))]]
    if t > loc - .06:
        k = out_back((t - loc + .06) / .28, 2); rr(c, -226, 96, 452, 330, 40); fillc(c, 'CFE9DF'); c.new_path(); c.move_to(-226, 330); c.curve_to(-90, 250, 40, 320, 226, 170); c.set_source_rgb(1, 1, 1); c.set_line_width(26); c.stroke(); [(c.new_path(), c.arc(0, 282, 30 + 120 * v, 0, 7), c.set_source_rgba(.94, .16, .24, .5 * (1 - v)), c.set_line_width(9), c.stroke()) for v in [((t - loc) * 1.2 + r) % 1 for r in (0, .5)]]
        yy = 282 - 190 * (1 - min(1, k)); c.new_path(); c.move_to(0, yy); c.curve_to(-26, yy - 50, -58, yy - 72, -58, yy - 112); c.arc(0, yy - 112, 58, math.pi, 2 * math.pi); c.curve_to(58, yy - 72, 26, yy - 50, 0, yy); c.close_path(); fill_stroke(c, rgb('F0283C'), 11); c.new_path(); c.arc(0, yy - 112, 22, 0, 7); fillc(c, PAPER)
from assets import phone as phone1
def s_911(c, t, u, d):
    c.set_source_rgb(*rgb('3A2E50')); c.paint(); glow(c, 620, 540, 900, rgb('7EA8FF'), .5); glow(c, 1500, 900, 900, SUN, .20)
    with Look(c, 960, 540, cam(u, d, 1.0, 1.04)):
        bust(c, 1380, 430, 186, t, mood='scared', look=(-.8, .2), hands=((-1.0, 3.2), (1.0, 3.2)), shiver=.15); phone1(c, 640, 560 + 8 * math.sin(t * 2.2), .80 * punch(u, .08), -.05, lambda c: screen911(c, t, S0('p1') - .05, A('p1', 3), '91%'))
        with light_('home6'): c.save(); c.translate(860, 800); c.rotate(.35); c.new_path(); c.arc(0, 0, 100, 0, 7); fill_stroke(c, EMBER, 20); rr(c, -40, 60, 260, 150, 50); fill_stroke(c, TEAL, 20); c.restore()
    vignette(c, .45)
def map6(c, t, a, b, e, x0=0.0):
    """The map of Night 1: his car, the snow on the road, a plow that waits, the sun."""
    c.set_source_rgb(*rgb('1A2058')); c.paint(); [(c.new_path(), c.save(), c.translate(420 + i * 40, 520 + i * 26), c.scale(1.9, 1), c.arc(0, 0, 90 + i * 95, 0, 7), c.restore(), c.set_source_rgba(1, 1, 1, .055), c.set_line_width(5), c.stroke()) for i in range(10)]
    def road(): c.new_path(); c.move_to(330, 720); c.curve_to(760, 800, 660, 470, 1000, 470); c.curve_to(1330, 470, 1200, 300, 1560, 330)
    for w, q in ((96, INK), (70, rgb('54609F'))): road(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*q); c.set_line_width(w); c.stroke()
    road(); c.set_source_rgb(*SUN_L); c.set_line_width(9); c.set_dash([32, 36]); c.stroke(); c.set_dash([])
    for i, (x, y) in enumerate(((770, 580), (930, 478), (1090, 466))):
        k = out_back((t - a - i * .09) / .25, 2) if t > a + i * .09 else 0
        if k > .02: c.save(); c.translate(x, y); c.scale(k * 1.15, k * 1.15); c.move_to(-95, 34); c.curve_to(-80, -30, -40, -46, -10, -26); c.curve_to(10, -76, 66, -60, 70, -10); c.curve_to(96, -8, 104, 20, 95, 34); c.close_path(); fill_stroke(c, rgb('F2F5FF'), 12); c.restore()
    v = (t * 1.1) % 1; c.new_path(); c.arc(350, 660, 50 + 130 * v, 0, 7); c.set_source_rgba(1, .39, .22, .6 * (1 - v)); c.set_line_width(12); c.stroke(); car(c, 350, 740, 360, lights=0, cover=.7, t=t, antenna=False)
    k = out_back((t - b + .06) / .28, 1.8) if t > b - .06 else 0; (plow_front(c, 1560, 400, 330 * k, t, .0, False) if k > .02 else None); k = out_back((t - e + .05) / .3, 2) if t > e - .05 else 0
    if k > .02:
        glow(c, 1130, 210, 420 * k, SUN, .7); c.save(); c.translate(1130, 210); c.scale(k * 1.05, k * 1.05); c.rotate(t * .6)
        for i in range(10): c.rotate(math.pi / 5); rr(c, -11, -150, 22, 48, 11); fill_stroke(c, SUN, 9)
        c.new_path(); c.arc(0, 0, 84, 0, 7); fill_stroke(c, SUN, 13); c.restore()
def s_map2(c, t, u, d):
    with Look(c, 960, 520, punch(u, .05) + .04 * u / d): map6(c, t, A('p1', 6), A('p1', 11), A('p1', 15))
    vignette(c, .4)
def s_word(c, t, u, d):
    """Two of him, two phones, the same word at the same time."""
    P_ = lambda s_: phone_ear
    for i, (x0, tod, lab) in enumerate(((0, 'year6', 'LAST YEAR'), (972, 'storm6', 'NOW'))):
        c.save(); c.rectangle(x0, 0, 948, H); c.clip(); c.translate(x0 - 486, 0)
        if i == 0: c.save(); c.translate(0, 0); incar6(c, t, 'year6', .45, None, lambda c: phonehim(c, 960, 520, 150, t), sn=.9, wheel=False); c.restore()
        else: stormbeach6(c, t, 1203, 1504, 2030, who=lambda c: (c.save(), c.translate(-.12, -.485), c.scale(.001, .001), phonehim(c, 0, 0, 74, t), c.restore()), swans=False, chair=False, lan=0, snow_=False); bliz6(c, t, .5, 1, .05, layers=(0, 1))
        c.restore()
    c.rectangle(945, 0, 30, H); fillc(c, INK); c.rectangle(954, 0, 12, H); fillc(c, PAPER)
    for x, w in ((474, 'LAST YEAR'), (1446, 'NOW')): text(c, w, x, 190, 96, SUN, stroke=18)
    vignette(c, .4)
def phonehim(c, x, y, r, t, mood='scared', look=(.3, 0)):
    bust(c, x, y, r, t, mood=mood, look=look, hands=((-1.05, 3.1), (1.22, .45)), bends=(1, -1)); c.save(); c.translate(x + r * 1.06, y + r * .22); c.rotate(.12); rr(c, -r * .15, -r * .62, r * .34, r * 1.16, r * .09); fill_stroke(c, rgb('2B2F5C'), r * .09); rr(c, -r * .10, -r * .52, r * .10, r * .9, r * .04); fillc(c, 'BFD8FF'); c.restore(); c.new_path(); c.arc(x + r * 1.26, y + r * .52, r * .27, 0, 7); fill_stroke(c, EMBER, r * .10)
def carball6(c, x, y, r, t, k=1.0, h=None, him=True, s=None, a=1.0):
    """Last year: a ball of that night, with his car in it."""
    s = s or r * 1.30; globe6(c, x, y, r, t, lambda c: road6(c, x - r * .02, y - r * .02, s, t, 'year6', hazard=blink6(t) if h is None else h, bury=.25, cover=.9, driver=dict(mood='scared', look=(.4, 0)) if him else None), a, k, None, 4, n=200)
def s_lastyear(c, t, u, d):
    """It is snowing there from another night."""
    k = ease((t - A('n1h', 6) + .25) / .8)
    with Look(c, cam(u, d, 960, 990), 560, cam(u, d, 1.0, 1.12)):
        lake6(c, t, 'storm6', hz=400, seed=3, cover=.6); carball6(c, 1130, 830, 400, t, a=k) if k > .02 else None
        if k < .98: c.push_group(); road6(c, 1122, 822, 520, t, 'year6', hazard=blink6(t), bury=.25, cover=.9); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(1 - k)
        bliz6(c, t, 1.0, 1.0, .16 * (1 - .4 * k)); shore6(c, 'storm6', 1000, 40, 5)
        with light_('storm6', .76): bback6(c, 380, 640, 118, t, tilt=.05)
    vignette(c, .45)
def s_alone2(c, t, u, d):
    """That is him, and there is nobody."""
    with Look(c, cam(u, d, 960, 990), cam(u, d, 540, 500), cam(u, d, 1.30, 1.0)): incar6(c, t, 'year6', .5, None, lambda c: bust(c, 960, 545, 140, t, mood='sad', look=(0, .5), shiver=.9, hands=((-.5, 2.2), (.5, 2.2))), sn=1.0, clock_='9:47', dark=.12)
    vignette(c, .6)
def s_werent(c, t, u, d):
    """He remembers a light. Now look for it."""
    q = A('n1i', 10) - .05; on = 1 - ease((t - q) / .35); k = pop(t, q + .25, .3)
    with Look(c, cam(u, d, 1000, 1060), cam(u, d, 500, 450), cam(u, d, 1.05, 1.22)):
        incar6(c, t, 'year6', .32, (1330, 372, .95 * on) if on > .02 else None, lambda c: bback6(c, 905, 560, 158, t, tilt=.04), gifts=True)
        if k > .02: c.save(); c.translate(1330, 372); c.scale(k, k); c.set_dash([20, 16]); c.new_path(); c.arc(0, 0, 58, 0, 7); c.set_source_rgb(*SUN); c.set_line_width(9); c.stroke(); c.set_dash([]); text(c, '?', 0, 26, 76, SUN, stroke=12); c.restore()
    vignette(c, .5)
def s_somebody2(c, t, u, d):
    """The place is empty."""
    q = .5 + .5 * math.sin(t * 5)
    with Look(c, 960, 540, cam(u, d, 1.0, 1.10)):
        lake6(c, t, 'storm6', hz=400, seed=3, cover=.45); c.save(); c.translate(1010, 720); c.set_dash([46, 34]); c.new_path(); c.arc(0, -150, 190, 0, 7); c.set_source_rgba(*SUN, .45 + .5 * q); c.set_line_width(12); c.stroke(); c.set_dash([]); c.restore(); bliz6(c, t, 1.0, 1.0, .22); shore6(c, 'storm6', 960, 40, 5)
        with light_('storm6', .74): stand6(c, 160, 1010, 560, t, counterhim(t, (.8, 0), 'scared'), lamp=.9, flap=1.0)
    vignette(c, .5)
T_SEES = Z('n1j', 12) + .62
def s_wait(c, t, u, d):
    """He waits for somebody. Next to him hangs a lantern."""
    k = ease((t - T_SEES) / .22)
    with Look(c, cam(u, d, 960, 860), 540, cam(u, d, 1.0, 1.12)):
        lake6(c, t, 'storm6', hz=330, seed=3, cover=.6)
        def me(c): c.save(); c.translate(-.12, -.475); c.scale(.001, .001); bust(c, 0, 0, 82, t, hands=((-1.35, 1.95), (1.35, 1.95)), mood='tired' if k < .5 else 'calm', look=(lerp(.7, -1.25, k), lerp(0, .15, k)), halo=False, tilt=.08 * (1 - k), blink=1 if A('n1j', 11) + .5 < t < A('n1j', 11) + .65 else 0); c.restore()
        with light_('storm6', .92): stand6(c, 1250, 1210, 1340, t, me, lamp=.9, flap=1.0)
        bliz6(c, t, .8, 1.0, .08)
    vignette(c, .45)
def s_oh(c, t, u, d):
    """Oh."""
    with Look(c, 960, 520, cam(u, d, 1.0, 1.12)):
        wall6(c, t, 'storm6', .78, 60, 0); glow(c, 1300, 500, 900, SUN, .25)
        with light_('storm6', .92): line(c, [(560, -60), (560, 90)], 26, inkk()); lantern6(c, 560, 70, 640, 0, t, .05 * math.sin(t * 3)); [(c.save(), c.new_path(), c.rectangle(440, 330, 240, 330), c.clip(), c.push_group(), head(c, 560, 500, 88, mood='shock', halo=False), (lambda g: (c.set_source(g), c.paint_with_alpha(.62)))(c.pop_group()), c.restore()) for _ in range(1)]
        bust(c, 1290, 500, 200, t, mood='shock', look=(-1.0, 0), spark=.9, hands=((-1, 3.4), (1, 3.4))); bliz6(c, t, .4, 1.0, .04, layers=(0,))
    vignette(c, .55)
def nosign6(c, x, y, r, k, icon, rot=0.0):
    if k <= .02: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k * r, k * r); c.new_path(); c.arc(0, 0, 1, 0, 7); fill_stroke(c, PAPER, .07, INK); c.save(); c.new_path(); c.arc(0, 0, .95, 0, 7); c.clip(); icon(c); c.restore(); q = rgb('E8354A')
    for w, col in ((.27, INK), (.17, q)): c.new_path(); c.arc(0, 0, .86, 0, 7); c.set_source_rgb(*col); c.set_line_width(w); c.stroke(); line(c, [(-.60, -.60), (.60, .60)], w, col)
    c.restore()
def stick6(c, x, y, s, col=INK, arms=((-.2, .15), (.2, .15))): c.new_path(); c.arc(x, y - s * .82, s * .17, 0, 7); fillc(c, col); [line(c, P_, s * .11, col) for P_ in ([(x, y - s * .62), (x, y - s * .32)], [(x, y - s * .32), (x - s * .16, y)], [(x, y - s * .32), (x + s * .16, y)], [(x + arms[0][0] * s, y - s * .58 + arms[0][1] * s), (x, y - s * .58), (x + arms[1][0] * s, y - s * .58 + arms[1][1] * s)])]
def ic_bliz(c): stick6(c, .16, .58, .95); [line(c, [(-.8, -.45 + .26 * i), (-.10 - .08 * (i % 2), -.45 + .26 * i)], .07, rgb('6FA8E8')) for i in range(5)]; [(c.new_path(), c.arc(-.1 + .3 * (i % 3), -.6 + .22 * (i % 5), .05, 0, 7), fillc(c, '6FA8E8')) for i in range(8)]
def ic_ice(c): c.rectangle(-1, .34, 2, .16); fillc(c, '8FD0F0'); c.rectangle(-1, .50, 2, .6); fillc(c, '2E7FB4'); stick6(c, 0, .34, .95); [line(c, P_, .05, (1, 1, 1)) for P_ in ([(0, .34), (-.10, .52)], [(0, .34), (.14, .50)], [(-.2, .36), (-.34, .5)])]
def ic_one(c): stick6(c, 0, .55, 1.12); [stick6(c, dx, .5, .8, rgb('C6CDE0')) for dx in (-.55, .55)]; stick6(c, 0, .55, 1.12)
def s_rules(c, t, u, d):
    """Three signs, all of them with a red line."""
    T3 = (S0('n1k') + .02, A('n1k', 6) - .03, A('n1k', 12) - .03); n = A('n1k', 15) - .05; sh = (t > n) * math.exp(-(t - n) * 1.6) if t > n else 0
    with Look(c, 960, 540, cam(u, d, 1.0, 1.04)):
        wall6(c, t, 'storm6', .80, 20, .8)
        for i, (a, f) in enumerate(zip(T3, (ic_bliz, ic_ice, ic_one))): nosign6(c, 400 + 560 * i, 470, 232, pop(t, a, .26), f, .02 * math.sin(t * 2 + i) + sh * .08 * math.sin(t * 31 + i * 2))
        gust6(c, t, .35, 6, 8)
        if t > n: k = ease((t - n) / .3); c.set_source_rgba(.75, .06, .10, .22 * k * (.7 + .3 * math.sin(t * 9))); c.paint()
    vignette(c, .45)
def s_already(c, t, u, d):
    """And yet there is somebody on the wall behind him."""
    k = ease((t - A('n1k', 24) + .2) / .8)
    with Look(c, 960, 520, cam(u, d, 1.0, 1.07)):
        wall6(c, t, 'storm6', .86, 60, 0, lamp=(300, 900)); c.push_group(); kfar6(c, 1360, 1150, 1050, t, lan=(.13, -.17), light=1.0, a=1, dark=(.05, .06, .14), col='14182E'); [(c.new_path(), c.arc(x_, y_, r_, 0, 7), fillc(c, INK)) for x_, y_, r_ in ((1360 + 1050 * .14, 1150 - 1050 * .97, 118),)]; g = c.pop_group(); c.set_source_rgba(.06, .08, .20, .60 * k); c.mask(g)
        with light_('storm6', .95): bust(c, 640, 500, 178, t, mood='sad' if k < .4 else 'calm', look=(.5, .1), hands=((-1, 3.2), (1, 3.2)), blink=1 if A('n1k', 27) < t < A('n1k', 27) + .12 else 0)
    vignette(c, .5)
def boat6(c, x, y, s, tilt=0.0, wob=0.0):
    ink = inkk(); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); c.new_path(); c.move_to(-.50, -.30); c.line_to(.56, -.30); c.curve_to(.50, -.10, .36, 0, .24, 0); c.line_to(-.36, 0); c.curve_to(-.44, -.04, -.48, -.14, -.50, -.30); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q('F4F0E6'), .035, ink); c.rectangle(-.50, -.32, 1.07, .07); fill_stroke(c, Q('E8505B'), .028, ink); c.restore()
def s_boat(c, t, u, d):
    """Somebody else's drawing, and good advice."""
    br = A('n1l', 17) + .35; k = clamp((t - br) / .35); q = ease(k); x = lerp(640, 900, clamp((t - S0('n1l')) / (br - S0('n1l')))); x0, x1 = 660, 1420; ph = t * 5.5 * (k <= 0)
    with Look(c, cam(u, d, 960, 990), 560, cam(u, d, 1.0, 1.05)):
        def on(c):
            if k <= 0: him29v(c, x, 556, 370, t, feet=TIw(ph), hands=((.24, .10), (.27, .12)), lean=.22, mood='calm', look=(.6, .2)); boat6(c, x + 330, 558, 400)
        cut6(c, t, 'storm6', 560, lambda x: 70 + 6 * math.sin(x * .01), on=on, creek=0, hz=300, crack=0)
        if k > 0:      # it breaks, and he is in a boat
            c.save(); c.rectangle(x0, 566, x1 - x0, 90); c.clip(); grad(c, 0, 560, 0, 655, ((0, '3E6E92'), (1, '1C4A70'))); c.paint(); c.restore(); wy = 566 + 6 * math.sin(t * 3); bx = x + 200 * q
            with light_('storm6', .86): c.save(); c.rectangle(bx - 260, 0, 700, wy - 40 + 60); c.clip(); him29v(c, bx - 20, wy + 60 - 120 * math.sin(math.pi * k) , 370, t, feet=((-.04, 0), (.16, 0)), hands=((-.26, -.10), (.28, -.06)), mood='happy' if t > br + .6 else 'shock', look=(.3, .2)); c.restore(); boat6(c, bx + 30, wy + 44, 520, .03 * math.sin(t * 3)); c.rectangle(x0, wy + 20, x1 - x0, 60); fillc(c, rgb('3E6E92'), .75); line(c, [(xx, wy + 20 + 5 * math.sin(xx * .03 + t * 5)) for xx in range(x0, x1 + 1, 20)], 7, rgb('CFE4F2')); [(c.save(), c.translate(a, wy + 26 + 6 * math.sin(t * 3 + a)), c.rotate(r_), c.rectangle(-70, -18, 140, 40), fill_stroke(c, rgb('BFE0F0'), 9, INK), c.restore()) for a, r_ in ((720, .3), (1330, -.35))]
            [puff(c, bx + 40 * (i - 6), wy - 260 * math.sin(math.pi * min(1, (t - br) * 1.4)) * abs(math.sin(i * 1.7)), 15, rgb('DCEFF8'), .9 * (1 - clamp((t - br) * 1.4))) for i in range(13)]; [line(c, [(x_, 555), (x_ + d_, 632)], 12, INK) for x_, d_ in ((x0, 14), (x1, -14))]
    vignette(c, .35)
def him29v(c, x, y, s, t, **k): return TI.him29(c, x, y, s, t, 'old', lit=.9, **k)
def s_eightboats(c, t, u, d):
    """Eight boats. They all look at him."""
    with Look(c, cam(u, d, 940, 990), 560, cam(u, d, 1.0, 1.04)):
        lake6(c, t, 'storm6', hz=360, seed=3, cover=.6); shore6(c, 'storm6', 740, 40, 2)
        with light_('storm6', .84): [swan6(c, 170 + 205 * i, 920 + 5 * math.sin(i * 2), 410, min(7, i + 1), t, None, 1.0, bury=.4, look=1.2 * (t > A('n1l', 30) - .05), blink=1 if 0 < t - A('n1l', 30) - .10 * i < .13 else 0, hook=i == 7) for i in range(8)]
        bliz6(c, t, .9, 1.0, .10)
    vignette(c, .42)
def s_lifeline(c, t, u, d):
    """Out along it, and back along it."""
    b = A('n1m', 13) - .1; go = ease(ramp(t, S0('n1m') + .3, b)); bk = ease(ramp(t, b + .3, S0('n1m') + 6.8)); x = lerp(560, 1500, go) - 700 * bk; back = t > b + .2; ph = t * 6.5
    with Look(c, 960, 560, cam(u, d, 1.0, 1.03)):
        lake6(c, t, 'white6', hz=330, seed=3, cover=1.0, trees=.0)
        with light_('white6', .92):
            line(c, [(300, 940), (300, 330)], 74, inkk()); line(c, [(300, 940), (300, 330)], 44, Q('C99A6A')); heap6(c, 220, 380, 330, 50, 5, None, 10); heap6(c, 180, 440, 946, 60, 6); y = 905; sag = 26 * (1 - go) + 14; P_ = sagline((318, 640), (x - 10, y - 178), sag); rope3(c, P_, 15); line(c, [(272, 630), (330, 650)], 26, inkk()); line(c, [(272, 650), (330, 630)], 14, Q('E9C79A')); him29v(c, x, y, 420, t, feet=TIw(ph) if (0 < go < 1 or 0 < bk < 1) else None, facing=-1 if back else 1, mood='calm' if back else 'scared', look=(.6, .1), hands=((.18, .12 + .05 * math.sin(ph)), (.24, .10 - .05 * math.sin(ph))) if back else ((-.15, .19), (.22, -.05)), lean=.12)
            q = pop(t, A('n1m', 16) - .05)
            if q > .02: c.save(); c.translate(900, 300); c.scale(q, q); [line(c, P2, w, cc) for w, cc in ((56, INK), (30, SUN)) for P2 in ([(260, 0), (-260, 0)], [(-160, -84), (-266, 0), (-160, 84)])]; c.restore()
        bliz6(c, t, 1.0, 1.0, .30)
    vignette(c, .35)
def indoors6(c, t, k=1.0):
    """Behind the counter: warm light, shelves."""
    grad(c, 0, 0, 0, H, ((0, '6A4A56'), (1, '3E2C48'))); c.paint(); [line(c, [(x, 0), (x, H)], 6, rgb('4E3848'), .8) for x in range(60, W, 140)]; glow(c, 960, 160, 1200, SUN, .50 * k)
    for yy in (330,): line(c, [(-20, yy), (W + 20, yy)], 40, INK); line(c, [(-20, yy), (W + 20, yy)], 22, rgb('A8683A')); [(rr(c, x, yy - 150, 108, 132, 16), fill_stroke(c, rgb(('F3C766', 'F48CA0', '8FD6C4', 'F4F0E6')[i % 4]), 12), rr(c, x - 6, yy - 164, 120, 30, 12), fill_stroke(c, rgb('8A5A4A'), 10)) for i, x in enumerate(range(60, W, 190))]
    rr(c, -40, 800, W + 80, 400, 10); fill_stroke(c, rgb('F4E8D8'), 18); c.rectangle(-40, 870, W + 80, 300); fillc(c, 'BFA58E')
def s_norope(c, t, u, d):
    """What he owes Mom."""
    q = pop(t, A('n1m', 29) - .1, .3)
    with Look(c, 960, 540, cam(u, d, 1.0, 1.05)):
        indoors6(c, t); bust(c, 560, 430, 160, t, mood='sad' if t < A('n1m', 25) else 'calm', look=(.8, .4), hands=((-1.6, 1.0) if t < A('n1m', 25) else (-1.0, 2.6), (1.6, 1.0) if t < A('n1m', 25) else (1.35, 2.1)))
        gift(c, 1080, 560, 330, rgb('E9E2F5'), rgb('CFC4E4'), bow=.02)
        if q > .02: c.save(); c.translate(1500, 600); c.rotate(.12 + .04 * math.sin(t * 2.4)); c.scale(q, q); line(c, [(-160, 40), (-250, 60)], 8, INK); rr(c, -160, -84, 330, 190, 24); fill_stroke(c, rgb('FFF6D8'), 13); text(c, 'TO: MOM', 4, -10, 72, INK, font='Schoolbell'); text(c, 'ribbon: later!', 4, 66, 50, rgb('E8354A'), font='Schoolbell'); c.restore()
        c.rectangle(-40, 890, W + 80, 300); fillc(c, 'BFA58E'); rr(c, -40, 860, W + 80, 60, 10); fill_stroke(c, rgb('F4E8D8'), 14)
    vignette(c, .4)
def s_spool(c, t, u, d):
    """Five hundred yards. It was on sale."""
    a = A('n1m', 35) - .25; k = clamp((t - a) / .22); fall = 1 - k * k; sh = 14 * math.exp(-max(0, t - a - .22) * 7) * (t > a + .22); s_ = pop(t, A('n1m', 41) - .1, .3)
    with Look(c, 960 + sh * noise(t * 11), 540 + sh * noise(t * 9, 1), cam(u, d, 1.0, 1.04)):
        indoors6(c, t); bust(c, 460, 440, 150, t, mood='shock' if k > .8 and t < a + 1.2 else 'smug' if t > A('n1m', 38) else 'calm', look=(.9, .1), hands=((-1.0, 3.0), (1.0, 3.0))); c.rectangle(-40, 890, W + 80, 300); fillc(c, 'BFA58E'); rr(c, -40, 860, W + 80, 60, 10); fill_stroke(c, rgb('F4E8D8'), 14)
        with light_('home6'): spool6(c, 1220, 560 - 900 * fall, 600, 1, t, 0, sale=False); (c.save(), c.translate(1540, 260), c.rotate(.16), c.scale(s_, s_), c.new_path(), [c.line_to(math.cos(math.pi * i / 14) * (190 if i % 2 else 150), math.sin(math.pi * i / 14) * (190 if i % 2 else 150)) for i in range(28)], c.close_path(), fill_stroke(c, SUN, 15), text(c, 'SALE', 0, 34, 104, rgb('E8354A')), c.restore()) if s_ > .02 else None
    vignette(c, .4)
def coat6(c, x, y, s, t=0.0, back=1.0, sw=0.0):
    """The lifeguard's winter coat, held up. x, y: its collar; s: its height."""
    ink = inkk(); c.save(); c.translate(x, y); c.rotate(.03 * math.sin(t * 2.6) + sw); c.scale(s, s); lw = .030
    for j in (-1, 1): line(c, [(j * .20, .10), (j * .40, .34), (j * .43, .60)], .21, ink); line(c, [(j * .20, .10), (j * .40, .34), (j * .43, .60)], .15, Q(COAT)); line(c, [(j * .415, .62), (j * .425, .66)], .22, ink); line(c, [(j * .415, .62), (j * .425, .66)], .16, Q(FURC))
    c.new_path(); c.move_to(-.20, .02); c.curve_to(-.30, .30, -.30, .70, -.36, 1.0); c.curve_to(-.12, 1.05, .12, 1.05, .36, 1.0); c.curve_to(.30, .70, .30, .30, .20, .02); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q(COAT), lw, ink); c.save(); c.rectangle(-.5, .92, 1.0, .2); c.clip(); c.new_path(); c.move_to(-.36, 1.0); c.curve_to(-.12, 1.05, .12, 1.05, .36, 1.0); c.line_to(.345, .92); c.line_to(-.345, .92); c.close_path(); fillc(c, Q(COAT_D)); c.restore(); text(c, 'LIFE', 0, .34, .19, Q(PAPER)); text(c, 'GUARD', 0, .52, .19, Q(PAPER)); line(c, [(-.17, .02), (.17, .02)], .17, ink); line(c, [(-.17, .02), (.17, .02)], .115, Q(FURC)); c.restore()
def s_coat(c, t, u, d):
    """Lost and found: sunglasses, a flip-flop, and a coat."""
    a = A('n1n', 2) - .12; k = out_back(clamp((t - a) / .45), 1.3) if t > a else 0
    with Look(c, 960, 540, cam(u, d, 1.0, 1.05)):
        indoors6(c, t)
        with light_('home6'):
            bust(c, 960, lerp(400, 340, k), 150, t, mood='calm', look=(0, .6)); (coat6(c, 960, lerp(860, 330, k), 560, t) if k > .02 else None); [(c.new_path(), c.arc(960 + j * 150, lerp(860, 345, k), 44, 0, 7), fill_stroke(c, EMBER, 15)) for j in (-1, 1) if k > .02]
            rr(c, 520, 700, 880, 420, 20); fill_stroke(c, rgb('C98E5E'), 18); text(c, 'LOST + FOUND', 960, 862, 116, PAPER, stroke=14)
            c.save(); c.translate(640, 684); c.rotate(-.2); [(rr(c, j * 66 - 52, -34, 104, 66, 26), fill_stroke(c, INK, 10, rgb('E8505B'))) for j in (-1, 1)]; c.restore(); c.save(); c.translate(1290, 686); c.rotate(.5); oval(c, 0, 0, 100, 40); fill_stroke(c, rgb('F3C766'), 12); line(c, [(-20, -30), (40, 0), (-20, 30)], 10, rgb('E8505B')); c.restore()
    vignette(c, .4)
def s_takes(c, t, u, d):
    """The coat, the lantern: and we have seen that shape before."""
    a = A('n1n', 11) - .10; k = ease((t - a) / .45); on = ease((t - A('n1n', 14) + .05) / .15); far = t > A('n1n', 15) + .28
    if not far:
        with Look(c, cam(u, d, 960, 930), 540, cam(u, d, 1.0, 1.06)):
            wall6(c, t, 'storm6', .84, 60, .6)
            with light_('storm6', lerp(.84, .96, on)):
                line(c, [(620, 1200), (620, 150)], 62, inkk()); line(c, [(620, 1200), (620, 150)], 36, Q('C99A6A')); line(c, [(620, 184), (780, 184), (780, 226)], 26, inkk()); hx, hy = lerp(780, 890, k), lerp(236, 420, k); r = 176; X, Y = 1240, 500; kbust6(c, X, Y, r, t, hands=(((hx - X) / r, (hy - Y) / r - .05) if t > a - .5 else (-1.05, 3.2), (1.05, 3.2)), bends=(-1, -1), mood='calm' if on < .5 else 'scared', look=(-.8, -.2 + .4 * k), spark=on); lantern6(c, hx, hy, 340, on, t, .06 * math.sin(t * 3)); c.new_path(); (c.arc(hx, hy + 6, 48, 0, 7), fill_stroke(c, Q(EMBER), 16, inkk())) if t > a - .1 else None
            bliz6(c, t, .4, 1.0, .05, layers=(0, 1))
    else:
        uu = t - A('n1n', 15) - .28; stormbeach6(c, t, 520, 900, 620, lamp=.4, lan=0, chair=False, swans=False); kfar6(c, 1180, 860, 420, t); bliz6(c, t, .6, 1.0, .05, layers=(0,)); glow(c, 1236, 450, 1500 * math.exp(-uu * 5), SUN_L, .9 * math.exp(-uu * 5))
    vignette(c, .5)

# ---------------- the whiteout ----------------
def push6(c, x, y, s, t, ph, bare=None, boat=True, lanlit=1.0, wave=16.0, ribbon=True, lean=.22, mood='scared', look=(.6, .1), xr=-200, yr=None, gap=.76, S=1.35, tight=0.0):
    """He pushes the swan in front of him; the lantern hangs from its beak, the ribbon runs back from his belt."""
    if ribbon: P_ = [(lerp(xr, x - s * .06, i / 26), lerp(yr if yr is not None else y - s * .02, y - s * .34, (i / 26) ** 1.4) + (1 - tight) * wave * math.sin(i * .9 - t * 5) * math.sin(math.pi * i / 26)) for i in range(27)]; ribline6(c, P_, 11, t)
    if boat: swan6(c, x + s * gap, y + 4, s * S, 7, t, None, .5, lan=.06 * math.sin(t * 3.1), lanlit=lanlit, tilt=.015 * math.sin(ph), hook=True)
    return keep6(c, x, y, s, t, 1, feet=TIw(ph, .11, .05), hands=((.27, .06), (.30, .10)) if boat else ((-.16, .16), (.17, .12)), lean=lean, bare=bare, lan=None if boat else 1, mood=mood, look=look)
def white6(c, t, k=1.0, rot=0.0, px=0.0):
    """Nothing. k: 1 not even a horizon."""
    lake6(c, t, 'white6', hz=430, seed=3, cover=1.0, trees=0, px=px); c.set_source_rgba(*rgb('D6DEEA'), .92 * k); c.paint(); R = random.Random(2)
    for i in range(12): soft(c, (R.uniform(0, 2600) - t * R.uniform(120, 300)) % 2600 - 340, R.uniform(0, H), R.uniform(300, 700), R.uniform(60, 160), (1, 1, 1) if i % 2 else rgb('A9B8D2'), .30)
def s_tensteps(c, t, u, d):
    """Ten steps."""
    k = ease((t - A('w1', 2)) / 1.7); x = lerp(700, 960, u / d); ph = t * 7
    with Look(c, 960, 560, cam(u, d, 1.0, 1.04)):
        lake6(c, t, 'storm6', hz=400, seed=3, cover=.75); px = 520 * u / d
        with light_('storm6', .86): stand6(c, 330 - px, 930, 720, t, None, lamp=.9, lan=0, flap=1.0, tie=1.0)
        c.set_source_rgba(*rgb('D6DEEA'), .93 * k); c.paint()
        with light_('white6', .92): push6(c, x, 920, 430, t, ph, xr=-105 - px, yr=850)
        bliz6(c, t, 1.0, 1.2, .16 + .2 * k)
    vignette(c, .3)
def s_boots2(c, t, u, d):
    """Down there are his boots. Probably."""
    k = ease((t - A('w1', 9)) / 1.3); top6(c, t, 'white6', 1.0, 200 * u, 100, 5); q = .5 + .5 * math.sin(t * 5)
    for j in (-1, 1): c.save(); c.translate(960 + j * 170, 560 + j * 60 * math.sin(t * 3.4)); c.rotate(j * .08); c.scale(430, 430); topboot6(c, .8); c.restore()
    c.set_source_rgba(*rgb('DCE4EF'), .96 * k); c.paint(); gust6(c, t, .9, 9, 22); bliz6(c, t, .8, 1.3, .2, layers=(0, 1)); vignette(c, .25)
def s_dontknow(c, t, u, d):
    """There is no up there, no road and no shore."""
    rot = .10 * math.sin(u * 1.1)
    with Look(c, 960, 540, cam(u, d, 1.25, .92), rot):
        c.save(); c.translate(960, 540); c.scale(1.5, 1.5); c.translate(-960, -540); white6(c, t); c.restore()
        with light_('white6', .90): push6(c, 900, 640, 190, t, t * 5, wave=9, xr=-700, yr=760)
    bliz6(c, t, 1.0, 1.4, .30); vignette(c, .25)
SIGNS = (('NIGHT 1', 0), ('NIGHT 26', 0), ('NIGHT 8', 0), ('NIGHT 31', 0), ('NIGHT 29', 0))
def s_when(c, t, u, d):
    """Signs come out of the white, and none of them is tonight."""
    white6(c, t, 1.0, 0, 300 * u)
    for i, (w, _) in enumerate(SIGNS):
        v = (u + .25 - i * .62) / 1.15
        if -.05 < v < 1.05:
            v = max(0.0, v); z = .35 + 1.9 * v ** 2; x = 960 + (1 if i % 2 else -1) * (190 + 900 * v ** 1.8); y = 640 + 330 * v ** 2; a = min(1, v * 2.4) * (1 - ease((v - .82) / .2)); c.push_group(); c.save(); c.translate(x, y); c.scale(z, z)
            with light_('white6', .92): line(c, [(0, 60), (0, -230)], 26, inkk()); line(c, [(0, 60), (0, -230)], 12, Q('C99A6A')); rr(c, -210, -330, 420, 130, 18); fill_stroke(c, Q('2B7FD0'), 14, inkk()); text(c, w, 0, -238, 82, Q(PAPER)); heap6(c, -205, 205, -330, 30, i, None, 7)
            c.restore(); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(clamp(a) * .92)
    with light_('white6', .92): kaway6(c, 960, 1040, 560, t * 6, t, None, lan=1); bliz6(c, t, 1.0, 1.3, .22); vignette(c, .25)
def s_mud(c, t, u, d):
    """The snow goes soft. It smells like the sea."""
    k = ease((t - A('w2', 2)) / 1.5); ph = t * 5.4; x = lerp(660, 860, u / d)
    with Look(c, 960, 620, cam(u, d, 1.12, 1.0)):
        flats6(c, t, 'mud6', True, 1.0, px=100 + 60 * u)
        with light_('mud6'): push6(c, x, 930, 440, t, ph, xr=-200, yr=960, lean=.18, mood='calm' if k > .7 else 'scared', look=(.6, -.2 if k > .7 else .1))
        c.set_source_rgba(*rgb('D6DEEA'), .95 * (1 - k)); c.paint(); bliz6(c, t, 1.0 * (1 - k), 1.0, .2 * (1 - k)) if k < .97 else None
        if k < .9:
            with light_('white6', lerp(.92, .8, k)): push6(c, x, 930, 440, t, ph, xr=-200, yr=960, lean=.18) if k < .35 else None
    vignette(c, .32)
def youngwalk6(c, x, y, s, t, ph, facing=1, boots='new', **k): return TI.him29(c, x, y, s, t, boots, facing=facing, feet=TIw(ph), lit=.92, **{**dict(mood='happy', look=(.5, 0)), **k})
def s_guy(c, t, u, d):
    """That one with the yellow backpack: the wrong way."""
    k = u / d
    with Look(c, 960, 600, cam(u, d, 1.0, 1.05)):
        flats6(c, t, 'mud6', True, 1.0, px=60)
        with light_('mud6'):
            for i in range(9): x = 760 + 62 * i + 0 * k; (oval(c, x, 842 - 2.6 * i, 12, 5), fillc(c, Q('6A4A66'), .8)) if x < lerp(1010, 1330, k) - 20 else None
            youngwalk6(c, lerp(1010, 1330, k), 830, 270, t, t * 7); kaway6(c, 470, 1010, 520, 0, t, None, lan=1, look=.10)
    vignette(c, .35)
def s_remember(c, t, u, d):
    """The mud took his boots."""
    a = A('w2', 28) - .1; k = out_back(clamp((t - a) / .3), 1.4) if t > a else 0; tug = .5 + .5 * math.sin(t * 9) if k == 0 else 0
    with Look(c, 960, 620, cam(u, d, 1.05, 1.12)):
        flats6(c, t, 'mud6', False, 1.0, px=700, hz=430)
        with light_('mud6'):
            oval(c, 900, 948, 330, 52); fillc(c, Q('7A5470')); oval(c, 900, 940, 300, 42); fillc(c, Q('5E3E5E')); TI.pair29(c, 880, 956, 140, .92, 0, t, .45); x = lerp(890, 1130, k); y = lerp(948, 960, k) - 190 * math.sin(math.pi * min(1, k)); TI.him29(c, x, y, 470, t, 'bare' if k > 0 else 'new', feet=((-.10, -.02 * tug), (.09, -.05 * tug)) if k == 0 else ((-.12, 0), (.12, 0)), hands=((-.24, -.12 - .05 * tug), (.26, -.10 - .05 * tug)), mood='shock' if k > 0 else 'scared', look=(-.5 if k > 0 else 0, .8), lit=.92, lean=.10 * tug)
            if 0 < t - a < .8: [puff(c, 900 + 34 * (i - 5), 930 - 240 * abs(math.sin(i * 1.9)) * math.sin(math.pi * clamp((t - a) / .8)), 15, Q('5E3E5E'), .9) for i in range(11)]
    vignette(c, .35)
LASTP = (1330, 940)
def polescene6(c, t, z=1.0, zx=960, zy=600, dash=0.0, boots=0.0, sign=True, **k):
    with Look(c, zx, zy, z):
        flats6(c, t, 'mud6', False, 1.0, px=420, hz=430)
        with light_('mud6'):
            NW.pole6(c, 1330, 950, 1.35); oval(c, 1330, 962, 130, 22); fillc(c, Q('6A4A66'), .8)
            if dash > .02: c.save(); c.translate(1120, 955); c.scale(dash, dash); c.set_dash([18, 14]); [(rr(c, dx - 44, -118, 74, 92, 18), c.set_source_rgb(*SUN), c.set_line_width(8), c.stroke(), rr(c, dx - 44, -46, 118, 44, 18), c.stroke()) for dx in (-70, 60)]; c.set_dash([]); c.restore()
            if boots > .02: TI.pair29(c, 1120, 962, 140 * boots, .95, 1.0, t)
            if k.get('who'): k['who'](c)
def s_pair(c, t, u, d):
    """The last pole. Right here."""
    k = pop(t, A('w2', 39) - .1, .35)
    def me(c): keep6(c, 690, 955, 520, t, 1, bare=None, lan=1, hands=((-.15, .19), (.16, .10)), mood='calm', look=(.7, .8) if t < A('w2', 44) else (.1, 1.6), blink=1 if A('w2', 46) < t < A('w2', 46) + .12 else 0)
    polescene6(c, t, cam(u, d, 1.0, 1.10), 960, 610, dash=k * (.92 + .08 * math.sin(t * 6)), who=me); vignette(c, .35)
def s_sitdown(c, t, u, d):
    """He puts them down where he found them."""
    a = A('w3', 7) - .05; k = ease((t - a) / .45); w = clamp((t - a - .75) / 1.6)
    def me(c):
        if t < a: keep6(c, 760, 955, 480, t, 1, bare=None, crouch=.95, feet=((-.02, 0), (.22, 0)), hands=((.18, .24), (.24, .28)), lean=.25, mood='calm', look=(.5, .9)); lantern6(c, 560, 822, 120, 1, t)
        elif w <= 0: keep6(c, 760, 955, 480, t, 1, bare=True, crouch=.5, lean=.45, hands=((.38, .20), (.40, .24)), mood='calm', look=(.6, .8)); lantern6(c, 560, 822, 120, 1, t)
        else: x = 760 - 330 * w; keep6(c, x, 955, 480, t, -1, bare=True, lan=1, feet=TIw(t * 6.4), hands=((-.15, .19), (.16, .10)), mood='calm', look=(.5, 0))
    polescene6(c, t, cam(u, d, 1.06, 1.14), 980, 640, boots=out_back(clamp((t - a - .10) / .3), 1.6) if t > a + .10 else 0, who=me); (glow(c, 1150, 800, 340, SUN, .20 * ease((t - a - .4) / .6))); fade_out(c, u, d, .35, rgb('D6DEEA')); vignette(c, .35)
def mini6(kind, t):
    """A small scene in a ball."""
    def f(c, x, y, r):
        with light_('four6', .86):
            if kind == 'booth': booth5(c, x, y, r * 1.45, t, 1.0, things='', spill=0)
            elif kind == 'tent': TE.tentout30(c, x, y, r * 1.0, t, glow_=.8, bury=.2)
            elif kind == 'pole': line(c, [(x, y), (x, y - r * 1.4)], r * .16, inkk()); line(c, [(x, y), (x, y - r * 1.4)], r * .09, Q('8A5A44')); [line(c, sagline((x - r, y - r * (1.1 - .1 * j)), (x, y - r * (1.3 - .1 * j)), r * .1), r * .03, inkk()) for j in (0, 1)]; bow(c, x, y - r * .7, r * .3, t, .4, .9)
            elif kind == 'tree': flat_pine(c, x, y, r * 1.5, Q('2E6A5E'), 3); bow(c, x + r * .1, y - r * .6, r * .28, t, .4, .9)
            elif kind == 'raft': line(c, [(x - r * .8, y - r * .1), (x + r * .8, y - r * .1)], r * .22, inkk()); line(c, [(x - r * .8, y - r * .1), (x + r * .8, y - r * .1)], r * .14, Q('FF8A2E')); head(c, x, y - r * .62, r * .30, mood='scared', halo=False)
            elif kind == 'fire': flame(c, x, y, r * .8, t); head(c, x + r * .45, y - r * .45, r * .24, mood='cold', look=(-.6, 0), halo=False)
    return f
WALKBY = (('tent', -300, 560, 150, 210, 11), ('booth', 260, 700, 210, 300, 12), ('fire', 760, 520, 120, 170, 13), ('pole', 1200, 760, 230, 330, 14), ('raft', 1720, 560, 150, 210, 15), ('tree', 2200, 720, 210, 300, 16), ('booth', 2700, 540, 130, 180, 17))
def s_walkby(c, t, u, d):
    """All of them, one after the other, like towns from a train."""
    white6(c, t, .92, 0, 200 * u)
    for kind, x, y, r, v, sd in sorted(WALKBY, key=lambda q: q[2]):
        X = x + 420 - v * u * 1.15; f = mini6(kind, t)
        if -r * 1.4 < X < W + r * 1.4: globe6(c, X, y, r, t + sd, lambda c: f(c, X, y - r * .02, r * .92), 1, 1.0, None, sd, n=70, tod='four6')
    with light_('white6', .92): kaway6(c, 960, 1040, 480, t * 6, t, True, lan=1)
    bliz6(c, t, .9, 1.0, .10, layers=(0, 1)); vignette(c, .25)
def flashin(c, u, k=.22): (c.set_source_rgba(*rgb('E6ECF4'), 1 - ease(u / k)), c.paint()) if u < k else None
def s_phone6(c, t, u, d): phonenight6(c, t, pick=1, ring=0, z=cam(u, d, 1.12, 1.25)); flashin(c, u); vignette(c, .35)
def s_bridge6(c, t, u, d): bridgenight6(c, t, 960, 660, cam(u, d, 1.25, 1.36), pop(t, A('w4', 22) - .1, .35)); flashin(c, u); vignette(c, .35)
def s_truck6(c, t, u, d): f = max([math.exp(-(t - a) * 7) if t > a else 0 for a in (S0('w4') + 6.3, S0('w4') + 6.55)]); trucknight6(c, t, f, cam(u, d, 1.0, 1.05)); flashin(c, u); vignette(c, .35)
def s_bed6(c, t, u, d): bednight6(c, t, u, 'tired' if u > 1.6 else 'calm'); flashin(c, u); vignette(c, .35)
PIECES = (('tree', 'NIGHT 28'), ('pole', 'NIGHT 26'), ('cord', ''), ('bridge', ''), ('mirror', ''), ('wheel', ''))
def s_piece(c, t, u, d):
    """Snip."""
    white6(c, t, 1.0, 0, 0); a = A('w5', 0) - .02; cut = [a + .27 * i for i in range(6)]
    for i in range(6):
        k = pop(t, cut[i], .24); x, y = 330 + 420 * (i % 3), 280 + 370 * (i // 3)
        if k > .02:
            c.save(); c.translate(x, y); c.scale(k, k); rr(c, -180, -160, 360, 320, 40); fill_stroke(c, rgb(('2A3E6E', '3A5A6E', '6A4A6E', '2E5A50', '4A3A5E', '7A5A4E')[i]), 14); c.save(); rr(c, -172, -152, 344, 304, 34); c.clip()
            if i == 0: line(c, [(-220, -40), (220, 30)], 60, INK); line(c, [(-220, -40), (220, 30)], 40, rgb('8A5A44'))
            elif i == 1: line(c, [(0, -200), (0, 200)], 78, INK); line(c, [(0, -200), (0, 200)], 54, rgb('A06A4E'))
            elif i == 2: P_ = [(-200 + 14 * j, -60 + 0.5 * j * 3 + 26 * math.sin(j * 1.9)) for j in range(30)]; line(c, P_, 30, INK); line(c, P_, 16, rgb('8E97B8'))
            elif i == 3: [(line(c, [(-220, yy), (220, yy)], 50, INK), line(c, [(-220, yy), (220, yy)], 32, rgb('A67A5A'))) for yy in (-90, 60)]
            elif i == 4: line(c, [(0, -200), (0, -70)], 26, INK); rr(c, -130, -100, 260, 110, 40); fill_stroke(c, rgb('BFD8EE'), 16)
            else: c.new_path(); c.arc(0, 30, 120, 0, 7); fill_stroke(c, rgb('3A3F5C'), 18); c.new_path(); c.arc(0, 30, 60, 0, 7); fill_stroke(c, rgb('9AA2BC'), 14)
            bow(c, 0, 10, 150 * k, t + i, .5, 1.0); c.restore(); c.restore()
    n = sum(1 for q in cut if t > q); lk = 1 - n / 6
    with light_('home6'): spool6(c, 1590, 380, 430, max(.02, lk), t, .02 * math.sin(t * 9), sale=False); s_ = min([abs(t - q) for q in cut]); o = .5 * clamp(s_ / .12); c.save(); c.translate(1600, 775); c.rotate(-.3); [(c.save(), c.rotate(j * (o + .06)), line(c, [(0, 0), (150, 0)], 40, INK), line(c, [(0, 0), (146, 0)], 22, rgb('C9D2E8')), line(c, [(0, 0), (-70, j * 10)], 40, INK), line(c, [(0, 0), (-70, j * 10)], 22, rgb('C9D2E8')), c.new_path(), c.arc(-112, j * 22, 42, 0, 7), c.set_source_rgb(*INK), c.set_line_width(38), c.stroke_preserve(), c.set_source_rgb(*rgb('E8505B')), c.set_line_width(20), c.stroke(), c.restore()) for j in (-1, 1)]; c.new_path(); c.arc(0, 0, 13, 0, 7); fillc(c, INK); c.restore()
    vignette(c, .25)
T_TWANG = A('w5', 13) + .22
def s_tight(c, t, u, d):
    """The line comes out of the snow, and then there is no more of it."""
    k = ease((t - T_TWANG + .7) / .65); q = t - T_TWANG; jerk = math.exp(-q * 5) * math.sin(q * 34) if q > 0 else 0; x = min(1050, 760 + 200 * u) - (34 * math.exp(-q * 4) if q > 0 else 0)
    with Look(c, 960, 560, cam(u, d, 1.0, 1.06)):
        white6(c, t, .97)
        with light_('white6', .92): ribline6(c, [(-60, 700), (-60, 701)], 1); push6(c, x, 920, 430, t, t * 7 if q < 0 else 0, True, wave=30, xr=-120, yr=760, lean=.24 if q < 0 else -.10, mood='scared' if q < 0 else 'shock', tight=k); (line(c, [(lerp(-120, x - 30, i / 30), lerp(760, 774, i / 30) + 26 * jerk * math.sin(math.pi * i / 30) * (1 if i % 2 else -1)) for i in range(31)], 7, rgb('FF6A7A'), .7) if q > 0 else None)
        bliz6(c, t, .9, 1.2, .16)
    if 0 < q < .6: stamp(c, 'TWANG', 520, 430, 130, q, rgb('FF6A7A'), -.08)
    vignette(c, .28)
def s_short(c, t, u, d):
    """And there it is, last year, a hundred and fifty steps away."""
    k = ease(u / .9); h = blink6(t); q = pop(t, A('w5', 16) - .05, .35)
    with Look(c, cam(u, d, 960, 1000), 560, cam(u, d, 1.0, 1.05)):
        lake6(c, t, 'year6', hz=430, cover=1.0, seed=4); glow(c, 1560, 560, 500, rgb('FF8A2E'), .35 * h); road6(c, 1560, 600, 330, t, 'year6', hazard=h, bury=.3, cover=.9)
        with light_('year6', .84): push6(c, 470, 950, 430, t, 0, True, xr=-220, yr=900, lean=.02, mood='calm', look=(.8, -.1), tight=1); 
        c.set_source_rgba(*rgb('D6DEEA'), .97 * (1 - k)); c.paint()
        if q > .02:
            [(c.save(), c.translate(1090 + 74 * i, 900 - 48 * i), c.scale(q, q * .5), c.rotate(-.4), oval(c, 0, 0, 27 - 2.6 * i, 15 - 1.2 * i), fillc(c, SUN, .95), c.restore()) for i in range(6)]; c.save(); c.translate(1240, 330); c.scale(q, q); text(c, '150 STEPS', 0, 0, 128, SUN, stroke=22); c.restore()
        bliz6(c, t, .9, 1.0, .10)
    vignette(c, .4)

# ---------------- what the clock says while he is lost ----------------
def walkhud(t, nm):
    if nm in ('s_tensteps', 's_boots2'): return ('NIGHT 1', 3 * 1440 + 1322 + int((t - S0('w1')) / 1.2))
    if nm == 's_dontknow': return ('NIGHT 1', None) if t > A('w1', 17) else ('NIGHT 1', 3 * 1440 + 1330)
    if nm == 's_when': i = int(t / .16); R = random.Random(i); return (f'NIGHT {R.choice((26, 8, 31, 14, 29, 5, 33, 19, 28, 11))}', R.randint(0, 1439))
    if nm in ('s_mud', 's_guy', 's_remember', 's_pair', 's_sitdown'): return ('NIGHT 29', 1087 + int((t - S0('w2')) / 4))
    if nm == 's_walkby': i = int(t / .22); R = random.Random(i + 7); return (f'NIGHT {R.randint(2, 33)}', R.randint(0, 1439))
    if nm == 's_phone6': return ('THE DESERT', 1262)
    if nm == 's_bridge6': return ('THE OLD BRIDGE', 227)
    if nm == 's_truck6': return ('NIGHT 31', 151)
    if nm == 's_bed6': return ('NIGHT 33', lerp(202, 382, clamp((t - A('w4', 38)) / 2.9)))
    if nm in ('s_piece', 's_tight'): return ('NIGHT ?', None)
    if nm == 's_short': return ('NIGHT 1', 3 * 1440 + 1307)
    return None

SHOTS_B = [(CS[1], s_stormcard), (S0('n1b') - .15, s_storm), (A('n1b', 14) - .06, s_three), (S0('n1c') - .10, s_closed), (A('n1c', 9) - .06, s_vanilla), (S0('n1d') - .10, s_nolight), (A('n1d', 8) - .06, s_acar), (S0('n1e') - .10, s_overthere), (A('n1e', 17) - .06, s_youknow), (A('n1e', 21) - .06, s_parked), (A('n1e', 25) - .04, s_also), (S0('n1f') - .10, s_911), (A('p1', 4) - .06, s_map2), (S0('n1g') - .10, s_word),
           (S0('n1h') - .12, s_lastyear), (A('n1h', 9) - .06, s_alone2), (S0('n1i') - .10, s_werent), (S0('n1j') - .10, s_somebody2), (A('n1j', 10) - .10, s_wait), (A('n1j', 13) - .10, s_oh), (S0('n1k') - .10, s_rules), (A('n1k', 20) - .06, s_already), (S0('n1l') - .10, s_boat), (A('n1l', 25) - .06, s_eightboats), (S0('n1m') - .10, s_lifeline), (A('n1m', 20) - .06, s_norope), (A('n1m', 32) - .06, s_spool), (S0('n1n') - .10, s_coat), (A('n1n', 8) - .06, s_takes),
           (S0('w1') - .30, s_tensteps), (A('w1', 8) - .06, s_boots2), (A('w1', 14) - .06, s_dontknow), (A('w1', 20) - .06, s_when), (S0('w2') - .12, s_mud), (A('w2', 11) - .08, s_guy), (A('w2', 22) - .06, s_remember), (A('w2', 31) - .06, s_pair), (S0('w3') - .10, s_sitdown), (S0('w4') - .10, s_walkby), (A('w4', 14) - .06, s_phone6), (A('w4', 19) - .06, s_bridge6), (A('w4', 26) - .06, s_truck6), (A('w4', 38) - .06, s_bed6), (S0('w5') - .10, s_piece), (A('w5', 7) - .06, s_tight), (A('w5', 14) + .30, s_short)]
