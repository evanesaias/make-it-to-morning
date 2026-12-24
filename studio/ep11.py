"""Episode 11: the cactus. A quiz whose signs hang on the arms of a cactus, and the cactus answers. After sunrise the clock turns into a thermometer, because out here the sun is the danger. It wears its STAY PUT sign to the end, and it does not stay put."""
import sys
from assets_desert import *

PLAN = [('hook', 0, .30), ('call', .08, .42), ('title', .08, .28), ('easy', .10, .40), ('acid', .08, .40), ('q1', .10, 1.75), ('a1', .02, .36), ('q2', .10, 1.75), ('a2', .02, .36), ('rat', .12, .42), ('sleep', .14, .95), ('sun', .14, .30), ('move', .10, .62), ('find', .12, .30), ('wave', .10, .32), ('no', .10, .42), ('end', .12, 2.45)]
L, TOTAL = timeline('ep11', PLAN)
CH = caption_chunks(L); SAY['ranger'] = rgb('9FE3A0')
hook, call, title, easy, acid, q1, a1, q2, a2, rat, sleep, sun, move, find, wave, no_, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and ch['t0'] > hook.at(8) - .10: ch['col'] = EMBER
M0, M1 = 1214, 1774      # 8:14 PM to sunrise at 5:34
minute = clock([(0, 1214), (title.t0, 1215), (easy.t0, 1216), (acid.t0, 1219), (q1.t0, 1223), (a1.t0, 1225), (a1.t1, 1228), (q2.t0 - .1, 1290), (a2.t0, 1293), (a2.t1, 1296), (rat.t0 - .1, 1384), (rat.t1, 1390), (sleep.t0, 1412), (sleep.at(8), 1416), (sleep.at(9) - .30, 1420), (sleep.at(9) + .04, 1620), (sleep.t1, 1622), (sun.t0 - .36, 1626), (sun.t0 + .04, 1774), (sun.at(5) - .10, 1780), (sun.at(5) + .30, 2040), (sun.t1, 2046), (move.at(5) - .1, 2050), (find.t0 - .1, 2130), (find.t0 + .1, 2140), (TOTAL, 2145)])
def deg(t):
    K = [(sun.at(5) - .1, 81), (sun.at(9) + .1, 100), (sun.t1, 101), (move.at(5), 102), (find.t0, 106), (TOTAL, 108)]
    for (a, x), (b, y) in zip(K, K[1:]):
        if t <= b: return lerp(x, y, ramp(t, a, b))
    return K[-1][1]
HIT = easy.at(7) - .02      # the sun pushes the moon back to the start
def dim(c, a, col=(.04, .02, .10)): wash(c, col, a)
def redflash(c, u):
    if 0 < u < .16: wash(c, (1, .2, .2), .26 * (1 - u / .16))
def put(c, r, k=1.0, s=1.0, rot=0.0, w=230, h=200, good=0.0):
    """The STAY PUT sign on its right arm. r: what saguaro() gave back."""
    m = r['mr']; board_sign(c, m[0], m[1] + (h * .5 + 60) * s, w * s, h * s, 'B', ('STAY', 'PUT'), None, TEAL, rot, m, good, 0, 64 * s, k, .84 * s)
GY = 1215

# ---------------- no water ----------------
def s_drop(c, t, u, d):
    """The last drop in the bottle."""
    a = .52; v = ramp(u, a, a + .42); by = 640 + 900 * v * v; sh = .10 * math.sin(u * 26) * (u < a)
    with Cam(c, 1.0 + .08 * ease(u / d), 470, 800):
        bg_(c, 'dusk'); signpost(c, 846, 1150, 380, (('WATER 31 MI', 1), ('SHADE', -1), ('HELP', 1)), .8); saguaro(c, 634, 1110, 320, t, .1, .15, .78, tod='dusk')
        bx, bw = 566, 502; bust(c, 372, 900, 165, t, hands=((-1.0, 3.0), ((bx + 46 - 372) / 165, (bw - 40 - 900) / 165)), front=(True, False), mood='woozy', look=(.9, -1.2), tilt=-.30, talk=.9 if u < a + .2 else .3); bottle(c, bx, bw, 330, 2.62 + sh, 0.0, t); sleeve_hand(c, bx + 46, bw - 40, 165)
        drop_(c, 488, 640 if u < a else by, 18 * clamp(u * 5 + .3) if u < a else 18)
    vignette(c, .45)
def sleeve_hand(c, x, y, r): c.arc(x, y, r * .27, 0, 2 * math.pi); fill_stroke(c, EMBER, r * .10); c.arc(x - r * .22, y + r * .14, r * .13, 0, 2 * math.pi); fill_stroke(c, EMBER, r * .09)
def s_sand(c, t, u, d):
    """The desert drinks it."""
    a = .20; v = ramp(u, 0, a); k = u - a
    with Cam(c, 1.0 + .06 * u / d, 540, 800, 0, shake(t, t - u + a, 8)):
        blit(c, cracked(c, 'dusk'), -110, 0); soft(c, 540, 800, 620, 620, rgb('FFB08A'), .22)
        if k < 0: soft(c, 540, 820, 30 + 60 * v, 18 + 30 * v, (.1, .03, .12), .5 * v); drop_(c, 540, lerp(-80, 800, v * v), 44)
        else:
            w = 1 - ease(ramp(k, .10, .55)); oval(c, 540, 820, 130 * w * min(1, k * 14), 70 * w * min(1, k * 14)); fillc(c, '4A1C40', .75); [drop_(c, 540 + dx * 1.5 * k / .3, 800 - vy * k + 2600 * k * k, 13) for dx, vy in ((-150, 640), (150, 700), (-60, 860), (70, 820)) if k < .5 and -vy * k + 2600 * k * k < 30]
            for i in range(5): q = clamp(k * 1.5 - i * .06); line(c, [(500 + 20 * i + 14 * math.sin(j * 1.1 + t * 7 + i), 800 - 260 * q - 22 * j) for j in range(5)], 9, PAPER, .8 * (1 - q)) if 0 < q < 1 else None
            text(c, 'TSSS', 540, 560, 110 * out_back(k / .22, 1.6), PAPER, stroke=15) if k > .06 else None
    vignette(c, .5)
def s_straw(c, t, u, d):
    """No."""
    a = hook.at(9) - .04; k = ease(ramp(u, .02, a - (t - u))); up = out_back(ramp(t, a, a + .20), 1.6); sx = lerp(500, 588, k) - 46 * ease(ramp(t, a, a + .16))
    with Cam(c, punch(u, .04) + .10 * ease(u / d), 610, 860, 0, shake(t, a, 14)):
        bg_(c, 'dusk'); shadow_of(c, lambda c: saguaro(c, 0, 0, 900, t, mound=0), 700, GY, .8, .16, .30); saguaro(c, 700, GY, 900, t, lerp(.9, .04, up), lerp(1.0, .03, up), .94, sweat=float(t > a + .1), flower=0, tod='dusk')
        hero(c, 300, GY, 480, mood='smug' if t < a else 'scared', look=(1.1, -.2), lean=.10 * k, hands=((-.13, .17), ((sx - 170 - 300) / 480, -.02))); straw(c, (sx - 190, 940), (sx, 922)); cross_(c, 560, 925, 130, t - a)
    redflash(c, t - a); vignette(c, .45)
def s_wide(c, t, u, d):
    """How small he is."""
    k = ease(u / d)
    with Cam(c, 1.22 - .22 * k, 560, 960):
        bg_(c, 'dusk', 860); saguaro(c, 610, 1090, 300, t, .1, .1, .75, tod='dusk'); hero(c, 480, 1092, 120, mood='scared', look=(-.6, 0)); dim(c, .16)
    vignette(c, .5)
def s_empty(c, t, u, d):
    """Something flies out."""
    a = .30; v = ramp(u, a, d + .2); sh = 14 * math.sin(t * 38) * (u < a)
    with Cam(c, punch(u, .06) + .04 * u / d, 540, 800):
        bg_(c, 'dusk', 1000); dim(c, .22); bottle(c, 500 + sh, 700, 760, math.pi - .10, 0.0, t)
        if u > a:
            x, y = 520 + 330 * v + 30 * math.sin(u * 13), 1090 - 420 * v + 40 * math.sin(u * 9); f = abs(math.sin(t * 30)); [(oval(c, x + q * 24 * (.3 + .7 * f), y - 8, 26 * (.3 + .7 * f), 34, q * .5), fill_stroke(c, rgb('F2E3C8'), 8)) for q in (-1, 1)]; oval(c, x, y, 9, 28); fill_stroke(c, rgb('B98A5A'), 7)
    vignette(c, .45)
def s_nosig(c, t, u, d):
    """Four empty bars."""
    k = out_back(ramp(u, 0, .22), 1.3)
    with Cam(c, 1.0 + .05 * u / d, 540, 800):
        bg_(c, 'night', 1000)
        def scr(c):
            c.set_source_rgb(*rgb('131A44')); c.paint()
            for i in range(4): h = 60 + 58 * i; rr(c, -170 + 90 * i, 40 - h, 62, h, 12); c.set_source_rgba(1, 1, 1, .22); c.fill()
            cross_(c, 0, -80, 120, u - .16); text(c, 'NO SIGNAL', 0, 190, 84, PAPER); text(c, '31 miles from anything', 0, 262, 44, rgb('9FB0E6'))
        phone(c, 540, lerp(1500, 760, k), .86, .04 * math.sin(t * 5), scr, 1.0); two_hands(c, lerp(2000, 1230, k))
    vignette(c, .5)
def s_big(c, t, u, d):
    """From him, all the way up."""
    k = ease(ramp(t, call.at(8) - .1, call.t1 - .05)); s = 2100; bx, by = 700, 1500; dy = lerp(0, 1.0, k) * (by - .815 * s - 760) * -1
    c.save(); c.translate(0, dy); c.set_source_surface(desert('night', 1180), -210, 0); q = c.get_source(); q.set_extend(cairo.EXTEND_REFLECT); c.paint(); saguaro(c, bx, by, s, t, .10, .10, .86, flower=ease(ramp(t, call.at(10), call.t1 + .2)), tod='night'); hero(c, 250, by, 470, mood='shock' if k > .1 else 'sad', look=(1, -1.3 if k > 0 else -.3)); c.restore(); vignette(c, .5)
def s_title(c, t, u, d):
    with Cam(c, 1.06 - .06 * ease(u / d), 540, 960):
        bg_(c, 'night', 1060); saguaro(c, 540, 1420, 560, t, 1.0, 1.0, .80, flower=1, tod='night'); hero(c, 330, 1424, 190, mood='scared', look=(.5, -1)); lgrad(c, 0, 300, 0, 960, ((0, '07081F', 0), (.3, '07081F', .40), (.8, '07081F', .40), (1, '07081F', 0))); c.rectangle(-60, 300, W + 120, 660); c.fill()
    with Cam(c, .97, CX, 640): title_words(c, u, 640)
    vignette(c, .55)

# ---------------- the easy part ----------------
def s_easy(c, t, u, d):
    """He can wait here all night."""
    with Cam(c, punch(u, .04) + .05 * u / d, 480, 900):
        bg_(c, 'night'); r = saguaro(c, 850, 1190, 760, t, .2, .15, .86, flower=1, tod='night'); c.save(); c.translate(300, 1150); c.rotate(-.35); rr(c, -80, -100, 160, 170, 44); fill_stroke(c, SUN, 13); rr(c, -52, -6, 104, 56, 18); fill_stroke(c, mix(SUN, INK, .15), 9); c.restore()
        c.save(); c.translate(640, 1172); c.rotate(-math.pi / 2 + .16); hero(c, 0, 0, 470, pack=False, facing=1, mood='happy' if u > .3 else 'calm', look=(.4, -.4), feet=((-.02, 0), (.13, .04 + .03 * math.sin(t * 7))), hands=((-.12, -.10), (.16, -.12))); c.restore()
    vignette(c, .5)
def s_problem(c, t, u, d):
    """There it is."""
    k = out_back(ramp(t, HIT - .30, HIT + .10), 1.2); y = lerp(1500, 760, k)
    with Cam(c, 1.0 + .06 * u / d, 540, 900, 0, shake(t, HIT, 16)):
        g = cairo.RadialGradient(540, y, 100, 540, y, 1500); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in ((0, 'FFD060'), (.35, 'FF7A35'), (1, '9E1F3C'))]; c.set_source(g); c.paint(); [(c.save(), c.translate(540, y), c.rotate(i * math.pi / 9 + t * .12), poly(c, [(0, 0), (1700, -150), (1700, 150)]), fillc(c, (1, .9, .4), .13), c.restore()) for i in range(9)]
        mad_sun(c, 540, y, 285, t, 1.0); Q = [(x, 1130 + 46 * math.sin(x / 210 + 1) + 26 * math.sin(x / 90)) for x in range(-60, W + 81, 20)]; poly(c, Q + [(W + 80, H + 40), (-60, H + 40)]); fillc(c, '3A1030'); hero(c, 540, 1190, 230, mood='scared', look=(0, -1.4), hands=((-.20, -.10), (.20, -.10))); drops(c, 540, 1010, 60, t, 5); shimmer(c, t, 1180, 1500, 6, .20)
    vignette(c, .42)

# ---------------- do not drink it ----------------
def s_acid(c, t, u, d):
    """Straight from the tap."""
    a = acid.at(9) - .06; f = .80 * ease(ramp(u, .15, a - (t - u))); ml = ease(ramp(t, a - .35, a + .75)); foot = 1185
    with Cam(c, punch(u, .04) + .06 * u / d, 560, 860, 0, shake(t, a, 9)):
        bg_(c, 'night', 1000); dim(c, .25); saguaro(c, 60, 2160, 2700, t, .1, .1, .92, holes=0, tod='night')
        rr(c, 270, 560, 170, 62, 20); fill_stroke(c, rgb('AEB7D6'), 14); rr(c, 400, 560, 64, 112, 20); fill_stroke(c, rgb('AEB7D6'), 14); rr(c, 330, 500, 40, 66, 10); fill_stroke(c, rgb('AEB7D6'), 12); rr(c, 296, 478, 108, 34, 16); fill_stroke(c, EMBER, 12)
        yy = foot - 520 * .96 * max(.02, f); line(c, [(432, 676), (432 + 3 * math.sin(t * 30), yy)], 26, INK) if u < a - (t - u) + .1 else None; line(c, [(432, 676), (432 + 3 * math.sin(t * 30), yy)], 14, rgb('9BE96A')) if u < a - (t - u) + .1 else None
        x0, y0, x1, y1 = 830, 440, 610, lerp(1080, foot - 520 * .80 - 6, ml); straw(c, (x0, y0), (lerp(x0, 610, .5 + .5), y1), 26) if u > .5 else None; tumbler(c, 560, foot, 520, max(.03, f), '7ADB4E', t, 1.0 + ml, ('CACTUS', 'WATER'))
        for i in range(9): v = (t * .8 + i / 9) % 1; puff(c, 610 + 60 * math.sin(i * 2 + v * 5), y1 - 30 - 300 * v, 14 + 44 * v, rgb('B8F28A'), .5 * (1 - v) * ml)
        z = out_back((t - a) / .24, 1.8); (c.save(), c.translate(800, 960), c.rotate(-.12), text(c, 'ACID', 0, 40, 150 * max(.05, z), rgb('B6F56A'), stroke=20), c.restore()) if t > a else None
    vignette(c, .45)
def tint_face(c, x, y, r, col, a): c.save(); c.arc(x, y, r * .95, 0, 2 * math.pi); c.clip(); c.rectangle(x - r, y - r * .28, 2 * r, r * 1.4); c.set_source_rgba(*rgb(col), a); c.fill(); c.restore()
def s_sick(c, t, u, d):
    """Not good."""
    x, y, r = 520 + 7 * math.sin(t * 26), 800, 178; g = ease(ramp(u, 0, .35))
    with Cam(c, punch(u, .06) + .08 * u / d, 540, 820):
        bg_(c, 'night', 980); saguaro(c, 950, 1500, 1180, t, .1, .1, .9, flower=1, tod='night'); bust(c, x, y, r, t, hands=((-1.2, 3.0), (.72, .98)), mood='sad', look=(0, .3), tilt=.05 * math.sin(t * 11)); tint_face(c, x, y, r, '7ED04A', .50 * g)
        for q in (-1, 1): c.arc(x + q * r * .74, y + r * .42, r * .30 * (.7 + .3 * g), 0, 2 * math.pi); fill_stroke(c, mix(MOON, rgb('8FDD55'), .60 * g), r * .09)
        sleeve(c, (x + r * .82, y + r * 1.75), (x + r * .12, y + r * .66), r, -1); [(c.new_path(), c.arc(x + r * 1.0 + 60 * i, y - r * 1.15 - 40 * i, 20 + 9 * i, t * 9, t * 9 + 4.6), c.set_source_rgb(*rgb('B6F56A')), c.set_line_width(9), c.stroke()) for i in range(3)]
    vignette(c, .45)
def s_raisin(c, t, u, d):
    """Drier."""
    k = ease(ramp(u, .05, .65)); r = lerp(170, 104, k); x, y = 540, lerp(810, 990, k)
    with Cam(c, punch(u, .04) + .05 * u / d, 540, 840):
        bg_(c, 'night', 980); dim(c, .10, (.3, .12, .05)); tumbleweed(c, lerp(-140, 1240, ramp(u, .25, d + .5)), 1100 - 70 * abs(math.sin(u * 7)), 88, t); bust(c, x, y, r, t, mood='tired', look=(0, .4), hands=((-1.0, 3.2), (1.0, 3.2)))
        c.save(); c.arc(x, y, r * .96, 0, 2 * math.pi); c.clip(); c.set_source_rgba(.55, .38, .28, .42 * k); c.paint(); R = random.Random(8)
        for i in range(17): a = R.uniform(0, 6.28); q = r * R.uniform(.35, .95); px, py = x + math.cos(a) * q, y + math.sin(a) * q; L_ = r * R.uniform(.22, .5); b = a + 1.57 + R.uniform(-.4, .4); c.new_path(); c.move_to(px - math.cos(b) * L_ / 2, py - math.sin(b) * L_ / 2); c.curve_to(px, py - 10, px, py + 12, px + math.cos(b) * L_ / 2, py + math.sin(b) * L_ / 2); c.set_source_rgba(*INK, .50 * k); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        c.restore(); c.save(); c.translate(x, y + r * .42 * k); c.rotate(.06 * math.sin(t * 6)); cap(c, lerp(r, 172, k), 19); c.restore()
    vignette(c, .5)

# ---------------- the quiz ----------------
def walk_icon(c, x, y): hero(c, x + 4, y + 62, 128, mood='calm', look=(1, 0), feet=((-.16, 0), (.16, -.03)), hands=((-.16, .10), (.17, .06)), sun=0)
def stay_icon(c, x, y): sit(c, x, y + 58, 118, 0, cross=True, mood='calm', sun=0)
def s_q1(c, t, u, d):
    """Its arms come down, and on each hangs a sign. When the time is up, one arm goes up again."""
    a, b, an = q1.at(1) - .06, q1.at(5) - .06, a1.at(0) - .02; lo = ease(ramp(u, .0, .34)); g = t - an; go = out_back(ramp(t, an, an + .34), 1.5) if g > 0 else 0; fa = ramp(t, an, an + .46)
    with Cam(c, 1.0 + .05 * u / d + .03 * go, 540, 860, 0, shake(t, an + .42, 10)):
        bg_(c, 'night'); al, ar = lerp(.1, 1.57, lo) + .75 * ease(ramp(t, an, an + .3)), lerp(.1, 1.57, lo) - 1.12 * go; r = saguaro(c, 540, GY + 10, 930, t, al, ar, .92, flower=1, tod='night', lr=.27, hl=.50, hr=.56)
        ml, mr = r['ml'], r['mr']; sw = .05 * math.sin(t * 3.1); board_sign(c, 212, (ml[1] if g < 0 else 0) + 215 + (765 + 420 * fa * fa if g >= 0 else 0), 330, 330, 'A', ('WALK', 'OUT'), walk_icon, EMBER, sw if g < 0 else sw + .5 * fa, (212 - 20, ml[1]) if g < 0 else None, 0, max(0, g - .02), 62, out_back((t - a) / .3, 1.5))
        board_sign(c, lerp(872, mr[0] + 40, min(1, go)), mr[1] + 215, 330, 330, 'B', ('STAY', 'PUT'), stay_icon, TEAL, -sw * (1 - go), (lerp(872, mr[0], min(1, go)), mr[1]), max(0, g - .05), 0, 62, out_back((t - b) / .3, 1.5) * (1 + .12 * go))
        look = 0 if t < a else -1.3 if t < b else 1.3 if t < q1.t1 + .1 else 1.2 * math.sin((t - q1.t1) * 4.4); hero(c, 540, GY + 14, 330, mood='calm' if g < 0 else 'happy', look=(look if g < 0 else 1, -.9), pack=False, hands=((-.15, .19), (.15, .19)) if g < 0 else ((-.20, -.12), (.20, -.12))); timer3(c, 540, 360, ramp(t, q1.t1, an - .02)) if q1.t1 - .02 < t < an else None
    vignette(c, .5)
def s_rule(c, t, u, d):
    """You are here. Stay here."""
    a = a1.at(4) - .10; v = ramp(t, a - .20, a); k = t - a
    with Cam(c, punch(u, .04) + .05 * u / d, 540, 940, 0, shake(t, a, 22)):
        bg_(c, 'night'); r = saguaro(c, 806, 1150, 720, t, .1, .15, .88, flower=1, tod='night'); put(c, r, 1, .74, .04 * math.sin(t * 2)); c.save(); c.translate(440, 1190); c.scale(1, .24); c.arc(0, 0, 330, 0, 2 * math.pi * clamp(u * 3)); c.restore(); c.set_source_rgba(*rgb('D9C8F0'), .95); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        sit(c, 370, 1212, 330, t, cross=True, mood='smug' if k > .1 else 'calm', look=(.7, -.6 if k < 0 else 0), blink=1 if .05 < k < .16 else 0)
        if v > 0:
            y = lerp(-300, 1190, v * v); soft(c, 600, 1196, 110, 24, (.05, .02, .10), .6 * v); sq = .10 * math.exp(-max(0, k) * 9) * math.cos(max(0, k) * 40) if k > 0 else 0; c.save(); c.translate(600, y); c.scale(1 + sq, 1 - sq); map_pin(c, 0, 0, 440); c.restore(); [puff(c, 600 + q * (60 + 260 * w), 1190 - 60 * w * (1 - w) * 2 - 20 * j, 20 + 50 * w, rgb('A892D8'), .7 * (1 - w)) for w in (clamp(k / .55),) for q in (-1, 1) for j in (0, 1)] if 0 < k < .55 else None
    vignette(c, .5)
def eat_icon(c, x, y): granola(c, x, y + 6, 150, -.2, .45)
def save_icon(c, x, y): c.save(); c.translate(x, y + 10); rr(c, -52, -58, 104, 118, 30); fill_stroke(c, SUN, 10); rr(c, -34, 2, 68, 40, 12); fill_stroke(c, mix(SUN, INK, .15), 7); c.restore(); granola(c, x, y - 48, 90, -1.35, .7)
def s_bar(c, t, u, d):
    """The most beautiful thing in the desert."""
    k = out_back(ramp(u, 0, .30), 1.3); y = lerp(1300, 760, k) + 8 * math.sin(t * 3)
    with Cam(c, 1.0 + .10 * ease(u / d), 540, 780):
        bg_(c, 'night', 1000); dim(c, .30); [(c.save(), c.translate(540, y), c.rotate(i * math.pi / 7 + t * .35), poly(c, [(0, 0), (1500, -120), (1500, 120)]), fillc(c, SUN_L, .16), c.restore()) for i in range(14)]; glow(c, 540, y, 620, SUN_L, .55)
        granola(c, 540, y, 760, -.10 + .04 * math.sin(t * 2.4), .42)
        for q in (-1, 1): sleeve(c, (540 + q * 700, 2060), (540 + q * 262, y + 116 - q * 26), 215, -q); sleeve_hand(c, 540 + q * 262, y + 110 - q * 26, 215)
        for i, (dx, dy) in enumerate(((-330, -210), (300, -230), (-120, -300), (390, -40), (-420, -20))): z = max(0, math.sin(t * 4 + i * 1.7)); [line(c, [(540 + dx - 34 * z * a, y + dy - 34 * z * b), (540 + dx + 34 * z * a, y + dy + 34 * z * b)], 9, PAPER) for a, b in ((1, 0), (0, 1))]
    vignette(c, .5)
def s_q2(c, t, u, d):
    """It looks over his head and holds out two signs."""
    a, b, an = q2.at(5) - .06, q2.at(8) - .06, a2.at(0) - .02; g = t - an; go = out_back(ramp(t, an, an + .30), 1.5) if g > 0 else 0; up = ease(ramp(u, .0, .26)); bx, by = 540, lerp(1120, 996, up) + 130 * ease(ramp(t, an + .05, an + .40)); near = .5 + .5 * math.sin(max(0, t - q2.t1) * 3.4 - 1.57) if t > q2.t1 else 0; by -= 46 * near * (g < 0)
    with Cam(c, punch(u, .04) + .05 * u / d, 540, 860, 0, shake(t, an, 9)):
        bg_(c, 'night', 1000); r = saguaro(c, 540, 1580, 1240, t, 1.05 + .5 * go, 1.05 - .75 * go, .92, flower=1, tod='night', hl=.52, hr=.52, ll=.30, lr=.30)
        bust(c, 540, 850, 128, t, hands=((-.62, (by - 850) / 128 + .25), (.62, (by - 850) / 128 + .25)), bends=(-1, 1), mood='happy' if g < 0 else 'sad', talk=.8 * near if g < 0 and t > q2.t1 else 0, look=(0, .6 if g < 0 else -.4)); granola(c, bx, by, 330, .03 * math.sin(t * 5), .42)
        for q in (-1, 1): sleeve_hand(c, 540 + q * 100, by + 34, 118)
        sw = .05 * math.sin(t * 3.3); ml, mr = r['ml'], r['mr']; board_sign(c, 200, 640 + (420 * ramp(t, an, an + .5) ** 2 if g > 0 else 0), 300, 290, 'A', ('EAT IT',), eat_icon, EMBER, sw + (.4 * ramp(t, an, an + .5) if g > 0 else 0), None, 0, max(0, g - .02), 62, out_back((t - a) / .3, 1.5)); board_sign(c, 880 - 14 * go, 640 - 30 * go, 300, 290, 'B', ('SAVE IT',), save_icon, TEAL, -sw * (1 - go), None, max(0, g - .05), 0, 58, out_back((t - b) / .3, 1.5) * (1 + .13 * go)); timer3(c, 540, 372, ramp(t, q2.t1, an - .02)) if q2.t1 - .02 < t < an else None
    vignette(c, .5)
def s_belly(c, t, u, d):
    """The kitchen is closed."""
    a = a2.at(5) - .1; k = out_back(ramp(u, .05, .34), 1.4); sh = 5 * math.sin(t * 24) * (t > a)
    with Cam(c, punch(u, .04) + .06 * u / d, 540, 900):
        bg_(c, 'night', 760); bust(c, 540, 560, 150, t, hands=((-1.95, 3.1), (1.95, 3.1)), mood='sad', look=(0, 1.2)); x, y, r = 540, 1010, 226 * max(.05, k); c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, rgb('FFB0A8'), 20, INK); c.arc(x, y, r - 14, 0, 2 * math.pi); c.set_source_rgb(*PAPER); c.set_line_width(12); c.stroke(); c.save(); c.arc(x, y, r - 20, 0, 2 * math.pi); c.clip(); lgrad(c, 0, y - r, 0, y + r, ((0, 'F58E8A'), (1, 'C4505E'))); c.paint()
        c.new_path(); c.move_to(x - 30 + sh, y - 230); c.curve_to(x - 20, y - 130, x + 20, y - 130, x + 60 + sh, y - 110); c.curve_to(x + 190 + sh, y - 90, x + 170 + sh, y + 130, x + 20 + sh, y + 136); c.curve_to(x - 150 + sh, y + 140, x - 170 + sh, y + 30, x - 90 + sh, y - 10); c.curve_to(x - 50, y - 40, x - 80, y - 130, x - 90 + sh, y - 230); c.close_path(); fill_stroke(c, rgb('FF8FA3'), 15)
        for q in (-1, 1): c.arc(x + 44 + q * 40 + sh, y - 20, 25, 0, 2 * math.pi); fill_stroke(c, (1, 1, 1), 8); c.arc(x + 44 + q * 40 + sh, y - 12, 10, 0, 2 * math.pi); fillc(c, INK); line(c, [(x + 44 + q * 60 + sh, y - 50), (x + 44 + q * 24 + sh, y - 62)], 9, INK)
        c.new_path(); c.arc(x + 44 + sh, y + 70, 28, math.pi * 1.15, math.pi * 1.85); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke(); c.save(); c.translate(x - 120, y + 60); c.rotate(-.35 + .16 * math.sin(t * 16) * (t > a)); tumbler(c, 0, 60, 130, 0, '5CC4F5', t, 0); c.restore(); granola(c, x + 70, y + 160, 170, .2, 0); c.restore()
        z = out_back((t - a) / .24, 1.7); (rr(c, 690, 700, 312 * max(.02, z), 120, 40), fill_stroke(c, PAPER, 13), poly(c, [(730, 800), (690, 870), (790, 812)]), fill_stroke(c, PAPER, 10), text(c, 'WATER?', 847, 784, 68, INK)) if z > .5 and t > a else None
    vignette(c, .45)

# ---------------- the kangaroo rat ----------------
def s_rat1(c, t, u, d):
    """It arrives."""
    a = .62; hx = lerp(-160, 470, ease(ramp(u, 0, a))); hop = 210 * abs(math.sin(math.pi * 2 * ramp(u, 0, a))); f = out_back((u - a) / .26, 1.6)
    with Cam(c, 1.0 + .10 * ease(ramp(u, a - .1, d)), 520, 980, 0, shake(t, t - u + a, 9)):
        bg_(c, 'night'); r = saguaro(c, 850, 1130, 620, t, .1, .2, .85, flower=1, tod='night'); put(c, r, 1, .66); soft(c, hx, 1204, 170, 26, (.05, .02, .10), .5); krat(c, hx, 1200, 440, t, 1, hop, look=(1, -.3), blink=1 if a + .32 < u < a + .42 else 0, tail=.12 * math.sin(u * 14) * (u < a))
        pill(c, 'KANGAROO RAT', 470, 600, 74, f, rgb('B5481F')); (line(c, [(470, 670), (490, 730)], 20, INK), line(c, [(470, 670), (490, 730)], 9, PAPER), poly(c, [(462, 726), (520, 718), (500, 770)]), fill_stroke(c, PAPER, 8)) if f > .7 else None
    vignette(c, .5)
def s_rat2(c, t, u, d):
    """Glasses of water so far: none."""
    a = rat.at(7) - .1; k = ramp(t, a, a + .9)
    with Cam(c, punch(u, .04) + .04 * u / d, 540, 860):
        vgrad(c, [(0, 'F7A64B'), (1, 'E8694A')], 0, H); [(c.save(), c.translate(540, 1000), c.rotate(i * math.pi / 8 + t * .05), poly(c, [(0, 0), (1700, -170), (1700, 170)]), fillc(c, (1, 1, .8), .10), c.restore()) for i in range(0, 16, 2)]
        rr(c, 110, 330, 860, 330, 44); fill_stroke(c, PAPER, 17); text(c, 'GLASSES OF WATER', 540, 410, 68, INK)
        for i in range(5):
            on = u > .10 + .09 * i; x = 220 + 160 * i; (tumbler(c, x, 570, 128, 0, '5CC4F5', t, 0), cross_(c, x, 512, 34, t - a - .10 * i, .9)) if on else None; text(c, f'YEAR {i + 1}', x, 625, 38, rgb('8A5A4A')) if on else None
        soft(c, 520, 1206, 230, 34, (.35, .05, .05), .45); krat(c, 500, 1200, 500, t, 1, 0, look=(.6, -1.0), smug=1 if t > a else 0, paw=ease(ramp(t, a - .1, a + .1)), tail=.08 * math.sin(t * 5))
    vignette(c, .30)
def s_rat3(c, t, u, d):
    """He tries."""
    a = rat.at(12) - .06; h = abs(math.sin(u * 8.2)); no = t > a
    with Cam(c, punch(u, .04) + .05 * u / d, 540, 940, 0, shake(t, a, 13)):
        bg_(c, 'night'); r = saguaro(c, 150, 1130, 620, t, .1, .2, .85, flower=1, tod='night'); x, y = 480, GY - (130 * h if not no else 0); w = .2 * math.sin(t * 9)
        for wd, cc in ((30, INK), (14, rgb('D9A05B'))): c.new_path(); c.move_to(x - 20, y - 190); c.curve_to(x - 130, y - 120, x - 200, y - 170 + 40 * w, x - 250, y - 290 + 60 * w); c.set_source_rgb(*cc); c.set_line_width(wd); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        puff(c, x - 254, y - 300 + 60 * w, 26, PAPER, 1); hd = hero(c, x, y, 440, pack=False, mood='happy' if not no else 'sad', look=(.6, .3), crouch=.5 * (1 - h) if not no else .3, feet=((-.06, -.02 * h), (.10, -.02 * h)), hands=((.10, .10), (.20, .10)))['head']
        for q, rt in ((-52, -.35), (40, .25)): c.save(); c.translate(hd[0] + q, hd[1] - 108); c.rotate(rt); oval(c, 0, -26, 30, 46); fill_stroke(c, rgb(FURR), 10); oval(c, 0, -22, 15, 28); fillc(c, 'F2A9A0'); c.restore()
        krat(c, 860, 1212, 330, t, -1, 0, look=(1, -.4), smug=1, blink=1 if a + .3 < t < a + .45 else 0); cross_(c, 690, 720, 92, t - a)
    redflash(c, t - a); vignette(c, .5)

# ---------------- asleep, and awake ----------------
def lids(c, k):
    """His own eyelids. k: 0 open, 1 shut."""
    if k <= .01: return
    for s in (-1, 1): y = lerp(-420, 962, k) if s < 0 else lerp(H + 420, 958, k); c.new_path(); c.move_to(-60, y - 200 * (1 - k) * s * -1); c.curve_to(300, y, 780, y, W + 60, y - 200 * (1 - k) * s * -1); c.line_to(W + 60, -80 if s < 0 else H + 80); c.line_to(-60, -80 if s < 0 else H + 80); c.close_path(); fill_stroke(c, mix(MOON_S, INK, .55), 26)
def pov(c, t, side, lean, s, near=0.0):
    """On his back, looking up. side: 1 it stands on his right, -1 on his left."""
    c.save(); c.translate(540, 760); c.rotate(.5 if side < 0 else 0); c.scale(1.35, 1.35); c.translate(-540, -760); c.set_source_surface(desert('late', 2300), -210, 0); q = c.get_source(); q.set_extend(cairo.EXTEND_REFLECT); c.paint(); c.restore(); x = 540 + side * lerp(500, 430, near)
    r = saguaro(c, x, 2080, s, t, .15 if side > 0 else .2, .15 if side > 0 else 1.0, .84, lean=-side * lean, flower=1, holes=1, mound=0, tod='late')
    m = r['mr']; board_sign(c, m[0], m[1] + 175, 250, 220, 'B', ('STAY', 'PUT'), None, TEAL, .05 * math.sin(t * 2), m, 0, 0, 68)
    for k in (-1, 1): line(c, [(540 + k * 90, 2000), (540 + k * 118, 1640)], 150, INK); line(c, [(540 + k * 90, 2000), (540 + k * 118, 1640)], 112, rgb('3A3F70')); rr(c, 540 + k * 124 - 84, 1500, 168, 210, 70); fill_stroke(c, EMBER, 18); [line(c, [(540 + k * 124 - 44, 1556 + 40 * i), (540 + k * 124 + 44, 1556 + 40 * i)], 11, mix(EMBER, INK, .45)) for i in range(3)]
def s_pov1(c, t, u, d):
    """On your right."""
    b = sleep.at(2) - .1; k = .42 * math.sin(math.pi * ramp(t, b, b + .55)) + ease(ramp(t, sleep.at(8) + .12, sleep.at(9) - .22)); pov(c, t, 1, .10, 1900); lids(c, min(1, k)); vignette(c, .5)
def s_pov2(c, t, u, d):
    """On your left."""
    k = 1 - ease(ramp(u, .16, .52)) * .72 - .28 * ease(ramp(u, .8, 1.0)); pov(c, t, -1, .13, 2050, 1.0); lids(c, max(0, k)); vignette(c, .5)
def s_awake(c, t, u, d):
    """He is sure it was on the other side."""
    k = ease(ramp(u, .10, .30)); q = ease(ramp(u, .55, .72))
    with Cam(c, 1.06 + .12 * ease(u / d), 520, 820, 3 * noise(t * 16)):
        bg_(c, 'late', 980); saguaro(c, 1000, 2060, 2010, t, .1, .1, .86, mound=0, tod='late'); bust(c, 440, 850, 190, t, mood='shock', look=(lerp(lerp(0, 1.5, k), -1.5, q), -.1), hands=((-1.55, 1.75), (1.45, 1.75)), bends=(-1, 1))
    vignette(c, .52)

# ---------------- the sun ----------------
def s_sunup(c, t, u, d):
    """You made it. Now the hard part."""
    g = ease(ramp(t, sun.at(1) - .1, sun.at(4) + .1)); md = ease(ramp(t, sun.at(4) + .15, sun.at(4) + .45)); sy = lerp(940, 520, g)
    with Cam(c, 1.05 + .04 * ease(u / d), 540, 900):
        bg_(c, 'dawn'); mad_sun(c, 290, sy, 112, t, md); bg_(c, 'dawn', sky=False); r = saguaro(c, 760, 1190, 720, t, .1, .2, .98, flower=.4, tod='dawn'); put(c, r, 1, .70); hero(c, 470, 1205, 420, mood='happy' if md < .5 else 'scared', look=(-1 if md > .3 else 0, -.6), hands=((-.21, -.22), (.21, -.22)) if .45 < g and md < .5 else ((-.15, .19), (.15, .19))); wash(c, (.12, .06, .26), .42 * (1 - g))
    vignette(c, .36)
def s_ten(c, t, u, d):
    """An egg on a rock."""
    a = sun.at(9) - .02; v = lerp(.45, 1.0, ease(ramp(u, .02, a - (t - u)))); bu = ramp(t, a, a + .9)
    with Cam(c, punch(u, .05) + .05 * u / d, 540, 880, 0, shake(t, a, 14)):
        bg_(c, 'hot'); mad_sun(c, 880, 470, 120, t, 1.0); shimmer(c, t, 900, 1260, 8, .5); mercury(c, 180, 470, 1000, v, t, bu); rock(c, 850, 1212, 440, 'hot', 3); egg(c, 846, 1046, 240, ease(ramp(u, .1, .8)), t); text(c, '100°', 226, 440, 140 * max(.02, out_back((t - a) / .24, 1.8)), rgb('F0283C'), stroke=18, stroke_col=PAPER) if t > a else None
        bust(c, 480, 800, 122, t, hands=((-1.05, 3.0), (1.05, 3.0)), mood='woozy', look=(.5, .4), talk=.7, tilt=.10 * math.sin(t * 3)); oval(c, 498, 886, 21, 38); fill_stroke(c, rgb('FF7F8E'), 9); drops(c, 480, 860, 130, t, 8)
    vignette(c, .30)
def stripe(c, x, y, sx, w0=62, w1=80, y1=H + 60, a=.42):
    """The one dark lane on the sand, over whoever stands in it."""
    poly(c, [(x - w0, y), (x + w0, y), (x + w1 + sx, y1), (x - w1 + sx, y1)]); fillc(c, (.18, .08, .36), a)
def s_stripe(c, t, u, d):
    """Breathe in."""
    k = ease(ramp(t, sun.at(14) - .1, sun.at(15) + .1)); hot = t > sun.at(16)
    with Cam(c, 1.0 + .12 * ease(u / d), 540, 980):
        bg_(c, 'hot'); mad_sun(c, 540, 440, 118, t, 1.0); shimmer(c, t, 900, 1500, 10, .45); r = saguaro(c, 540, 1010, 560, t, .05, .05, 1.0, tod='hot'); put(c, r, 1, .55); stripe(c, 540, 1010, 0, 48, 76); x = 540; hero(c, x, 1220, lerp(400, 430, k), pack=False, mood='scared' if not hot else 'calm', look=(0, -.2), feet=((-.035, 0), (.035, 0)), hands=((lerp(-.17, -.055, k), lerp(.17, .245, k)), (lerp(.17, .055, k), lerp(.17, .245, k)))); c.save(); c.rectangle(0, 1010 - 150, W, 420); c.clip(); stripe(c, 540, 1010, 0, 48, 76, a=.24); c.restore()
        if k < .9: [puff(c, 540 + q * 70 + 14 * math.sin(t * 9 + i), 1050 - 90 * v, 9 + 16 * v, PAPER, .8 * (1 - v)) for q in (-1, 1) for i in range(3) for v in ((t * 1.6 + i / 3) % 1,)]
    vignette(c, .28)
def s_weird(c, t, u, d):
    """Something is odd."""
    a = move.at(3) - .05; k = ease(ramp(t, a, a + .30))
    with Cam(c, 1.0 + .12 * ease(u / d), 520, 840):
        bg_(c, 'hot', 1000); shimmer(c, t, 1000, 1500, 7, .4); saguaro(c, 1000, 2080, 1960, t, .1, .1, 1.0, mound=0, tod='hot'); bust(c, 440, 850, 185, t, mood='calm', look=(1.5 * k, -.1 * k), tilt=.06 * k, blink=1 if .25 < u < .36 else 0, hands=((-1.0, 3.2), (.5, 1.15))); wash(c, (.18, .08, .36), .16); drops(c, 460, 800, 170, t, 4)
    vignette(c, .34)
LAPSE = ((-1, 230, 560, 330), (0, 540, 400, 540), (1, 860, 520, 770))
def s_lapse(c, t, u, d):
    """Three times of day. It is always between him and the sun, and nobody sees it walk."""
    i = min(2, int(3 * u / d)); sd, sx, sy, cx = LAPSE[i]; cy = 1090 if i == 1 else 1195; hx, hy = 560 if i != 1 else 545, 1215; dx = (hx - cx) / 640 * 1.25; dy = (hy - cy) / 640 + .10
    with Cam(c, 1.0 + .02 * i, 540, 940):
        bg_(c, 'hot'); mad_sun(c, sx, sy, 104, t, 1.0); shimmer(c, t, 900, 1500, 8, .4); q = {-1: .30, 0: .02, 1: -.30}[sd]; shadow_of(c, lambda c: oval(c, 0, -60, 90, 60) or fillc(c, INK), 900 if i == 0 else 170, 1330, q * 5, .30, .30); rock(c, 900 if i == 0 else 170, 1330, 190, 'hot', 1)
        dr = lambda c: saguaro(c, 0, 0, 640, t, .05, .1, 1, mound=0); shadow_of(c, dr, cx, cy, dx, dy, .42, (.18, .08, .36)); r = saguaro(c, cx, cy, 640, t, .05, .1, 1.0, tod='hot'); put(c, r, 1, .60); sit(c, hx, hy, 250, t, cross=True, mood='calm' if i == 0 else 'scared' if i == 2 else 'shock', look=(-1.2, -.8) if i == 0 else (0, -1.4) if i == 1 else (1.2, -.8)); c.save(); c.rectangle(hx - 150, hy - 290, 300, 300); c.clip(); shadow_of(c, dr, cx, cy, dx, dy + .02, .20, (.18, .08, .36)); c.restore()
    wash(c, (1, 1, .9), .55 * (1 - (u - i * d / 3) / .10)) if 0 <= u - i * d / 3 < .10 else None; vignette(c, .28)
def s_follow(c, t, u, d):
    """He leans left. He leans right. He looks round."""
    a = move.at(11) + .16; w = math.sin(min(u, a - (t - u)) * 5.6); cat = t > a; x = 540 + (150 * w if not cat else 0); lag = 150 * math.sin(max(0, min(u - .13, a - (t - u))) * 5.6) if not cat else 0
    with Cam(c, 1.0 + .10 * ease(u / d), 540, 980):
        bg_(c, 'hot'); mad_sun(c, 540, 420, 112, t, 1.0); shimmer(c, t, 900, 1500, 9, .4); cx = 540 + lag; r = saguaro(c, cx, 1060, 640, t, .05, .1, 1.0, lean=.0009 * lag, feet=0 if cat else abs(math.cos(u * 5.6)), tod='hot'); put(c, r, 1, .60, .003 * lag); stripe(c, cx, 1060, 0, 52, 80)
        [puff(c, cx - 80 * (1 if lag > 0 else -1), 1060 - 12 * i, 12 + 8 * i, rgb('FFE7A6'), .5) for i in range(3)] if not cat and abs(math.cos(u * 5.6)) > .4 else None
        hero(c, x, 1235, 420, pack=False, lean=.0016 * (x - 540) if not cat else 0, mood='calm' if not cat else 'shock', look=(1.2 * w, 0) if not cat else (0, 0), hands=((-.14, .20), (.14, .20))); c.save(); c.rectangle(0, 860, W, 390); c.clip(); stripe(c, cx, 1060, 0, 52, 80, a=.22); c.restore(); text(c, '?', 372, 830, 170 * max(.02, out_back((t - a) / .22, 2)), SUN, stroke=19) if cat else None
    vignette(c, .28)

# ---------------- found ----------------
def s_find(c, t, u, d):
    """A truck, a hat, a bottle."""
    k = out_cubic(ramp(u, 0, .95)); a = find.at(4) - .05; ok = t > a + .1; dr = ease(ramp(t, a + .1, a + .9))
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 900):
        bg_(c, 'hot'); mad_sun(c, 200, 450, 92, t, .8); r = saguaro(c, 158, 1130, 520, t, .05, .1, 1.0, tod='hot'); put(c, r, 1, .56); truck(c, lerp(1700, 850, k), 1130, 600, t, 1 - .75 * ramp(u, .95, 1.4), 1 - ramp(u, .7, .95)); hero(c, 440, 1240, 420, pack=False, mood='happy' if ok else 'shock', look=(1, 0) if not ok else (0, -.4), tilt=-.38 * ease(ramp(t, a + .1, a + .3)), hands=((-.15, .19), (.13, -.13)) if ok else ((-.2, -.2), (.2, -.2)))
        if ok: bottle(c, 506, 885, 176, -2.05, 1 - .9 * dr, t); [drop_(c, 452 + 20 * math.sin(i * 2), 960 + 220 * v, 11) for i in range(4) for v in ((t * 2 + i / 4) % 1,)]
    vignette(c, .28)
def s_wave(c, t, u, d):
    """She shows him how it waved."""
    w = 16 * math.sin(t * 13) * ramp(t, wave.at(4) - .1, wave.at(4)); k = ease(ramp(t, wave.at(3) - .1, wave.at(4)))
    with Cam(c, punch(u, .04) + .06 * u / d, 540, 860):
        bg_(c, 'hot', 940); shimmer(c, t, 940, 1300, 6, .35); r = saguaro(c, 180, 1150, 560, t, .05, .1, 1.0, tod='hot'); put(c, r, 1, .52); truck(c, 980, 1130, 620, t, 0, 0); ranger(c, 600, 800, 150, t, hands=((-1.0, 3.2), (lerp(1.0, 1.75, k) + w / 150, lerp(3.2, -.65, k))), bends=(1, 1), talk=talk_amt(wave, t), look=(-.6, 0), blink=1 if .3 < u < .4 else 0, shades=0)
    vignette(c, .28)
def s_alone(c, t, u, d):
    """True."""
    with Cam(c, punch(u, .04) + .06 * u / d, 540, 900):
        bg_(c, 'hot', 960); shimmer(c, t, 960, 1400, 7, .4); bust(c, 540, 850, 160, t, mood='calm' if t < no_.at(4) - .05 else 'sad', look=(.8, 0) if t < no_.at(4) - .05 else (0, .8), hands=((-1.0, 3.2), (1.0, 3.2)), blink=1 if .35 < u < .45 else 0); tumbleweed(c, lerp(1220, -120, u / d), 1180 - 60 * abs(math.sin(u * 8)), 70, -t)
    vignette(c, .28)
def s_have(c, t, u, d):
    """Best friends."""
    k = out_back(ramp(u, 0, .30), 1.3); a = no_.at(8) - .05
    with Cam(c, punch(u, .05) + .04 * u / d, 560, 880):
        bg_(c, 'hot', 960); shimmer(c, t, 960, 1400, 7, .4); x = lerp(1300, 800, k); r = saguaro(c, x, 2030, 1750, t, 3.14, .1, 1.0, mound=0, tod='hot', hl=.02, ll=.09, hr=.60, lr=.18); put(c, r, 1, 1.0); bust(c, 400, 860, 160, t, mood='happy', look=(.6, -.2), hands=((-1.0, 3.2), (1.75 if t > .3 else 1.0, 1.55)), tilt=.08); c.save(); c.translate(x, 1660); c.scale(1180, 1180); _tube_(c, [(-.05, -.505), (-.12, -.520), (-.19, -.527), (-.26, -.522), (-.33, -.505), (-.40, -.468), (-.455, -.415)]); c.restore(); [line(c, [(250 + 34 * math.cos(q), 1010 + 34 * math.sin(q)), (250 + 70 * math.cos(q), 1010 + 70 * math.sin(q))], 11, rgb('F0283C')) for q in (-2.9, -2.3, -1.7, -1.1)] if t > a else None
    vignette(c, .28)
def _tube_(c, P):
    from assets_desert import _tube
    _tube(c, P, .110, lambda col: rgb(col), INK, .0135, 1)
def s_sir(c, t, u, d):
    """She takes a second look."""
    k = ease(ramp(u, .12, .42))
    with Cam(c, 1.04 + .16 * ease(u / d), 540, 760):
        bg_(c, 'hot', 1040); shimmer(c, t, 1040, 1500, 5, .3); ranger(c, 540, 840, 205, t, hands=((-1.0, 3.2), (.62, .62 + .2 * (1 - k))), bends=(1, -1), talk=talk_amt(end, t), look=(-.9, -.1), mood='worry', shades=lerp(1.0, .50, k), tilt=-.05 * k)
    vignette(c, .30)
def s_end(c, t, u, d):
    """It was only being polite."""
    a, b = end.t1 + .38, end.t1 + .86; bl = a < t < a + .16; k = ease(ramp(t, b, b + .26)); w = .34 * math.sin((t - b) * 13.5) * k; ang = lerp(.04, .62, k) + w; z = ease(ramp(t, end.at(3), end.t1 + .7))
    with Cam(c, 1.0 + .34 * z, 540, 830):
        bg_(c, 'hot', 900); shimmer(c, t, 900, 1300, 9, .5); dr = lambda c: saguaro(c, 0, 0, 700, t, ang, .05, 1, mound=0); shadow_of(c, dr, 540, 1140, -.38, .20, .30, (.18, .08, .36)); r = saguaro(c, 540, 1140, 700, t, ang, .05, 1.0, blink=float(bl), tod='hot'); put(c, r, 1, .74, .03 * math.sin(t * 2))
        [(c.new_path(), c.arc(r['tl'][0], r['tl'][1], 62 + 26 * i, -2.7 + q_, -2.1 + q_), c.set_source_rgba(*PAPER, .9 * k), c.set_line_width(9), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for i in range(2) for q_ in (0, 2.4)] if k > .5 else None
    dn = 330 * ease(ramp(t, end.t1 - .1, end.t1 + .7)) - 60 * math.sin(math.pi * ramp(t, b + .42, b + .66)); c.save(); c.translate(0, dn); x, y, r_ = 200, 1420, 150; c.new_path(); c.move_to(x - r_ * 1.18, y + r_ * 6); c.curve_to(x - r_ * 1.22, y + r_ * 1.9, x - r_ * 1.02, y + r_ * 1.16, x, y + r_ * 1.02); c.curve_to(x + r_ * 1.02, y + r_ * 1.16, x + r_ * 1.22, y + r_ * 1.9, x + r_ * 1.18, y + r_ * 6); c.close_path(); fill_stroke(c, TEAL, r_ * .115); head(c, x, y, r_, face=False, halo=False, tilt=.06); ranger(c, 880, 1400, 150, t, hands=(None, None), face_=False, tilt=-.05); c.restore(); [text(c, '!', x_, y_ + dn - 330, 170 * max(.02, out_back((t - b - .42) / .2, 2)), SUN, stroke=19) for x_, y_ in ((200, 1510), (880, 1474))] if t > b + .42 else None; vignette(c, .28)

SHOTS = [(0, s_drop), (hook.at(5) - .06, s_sand), (hook.at(8) - .08, s_straw), (call.t0 - .08, s_wide), (call.at(2) - .06, s_empty), (call.at(4) - .06, s_nosig), (call.at(6) - .08, s_big), (title.t0 - .06, s_title), (easy.t0 - .08, s_easy), (easy.at(4) - .08, s_problem), (acid.t0 - .08, s_acid), (acid.at(10) - .06, s_sick), (acid.at(13) - .06, s_raisin),
         (q1.t0 - .08, s_q1), (a1.at(2) - .06, s_rule), (q2.t0 - .08, s_bar), (q2.at(5) - .24, s_q2), (a2.at(2) - .06, s_belly), (rat.t0 - .10, s_rat1), (rat.at(4) - .06, s_rat2), (rat.at(10) - .08, s_rat3), (sleep.t0 - .10, s_pov1), (sleep.at(9) - .20, s_pov2), (sleep.t1 + .12, s_awake),
         (sun.t0 - .08, s_sunup), (sun.at(5) - .08, s_ten), (sun.at(11) - .06, s_stripe), (move.t0 - .08, s_weird), (move.at(5) - .06, s_lapse), (move.at(9) - .10, s_follow), (find.t0 - .08, s_find), (wave.t0 - .08, s_wave), (no_.t0 - .08, s_alone), (no_.at(5) - .06, s_have), (end.t0 - .08, s_sir), (end.at(1) - .08, s_end)]
STARTS = [a for a, _ in SHOTS] + [TOTAL]

def draw(c, t):
    c.set_source_rgb(*rgb('120F38')); c.paint(); SUNNY[0] = ease(ramp(t, sun.at(1), sun.at(4) + .2))
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore()
    if f in (s_easy, s_problem):      # the moon runs along the bar, and then it meets the sun
        run = ease(ramp(t, easy.t0, easy.at(3) + .25)); back = ease(ramp(t, HIT, HIT + .22)); k = ramp(t, easy.at(4), HIT); jx = shake(t, HIT, 26)
        c.save(); c.translate(jx, 0); night_clock(c, lerp(lerp(1216, 1766, run), 1218, back), M0, M1, 1.0, 1.6 * math.exp(-((t - HIT) * 5) ** 2)); mad_sun(c, 938, 214, lerp(24, 46, ease(k)) + 10 * math.exp(-max(0, t - HIT) * 6) * (t > HIT), t, ease(k)) if k > 0 else None; c.restore()
    elif t >= sun.at(5) - .08: heat_hud(c, minute(t), deg(t), t, 1.0 if f is not s_end else 1 - ease(ramp(t, end.t1 - .1, end.t1 + .25)))
    elif f is not s_title: night_clock(c, minute(t), M0, M1, 1.0, math.exp(-((t - sun.t0 - .2) * 2.2) ** 2) * 1.4)
    draw_caption(c, CH, t, CAP_Y, hide=('title',))
    if sun.t0 - .08 <= t < sun.t0 + .06: wash(c, (1, .97, .86), .55 * (1 - (t - sun.t0 + .08) / .14))

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/ep11_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
