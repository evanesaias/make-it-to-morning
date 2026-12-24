"""Episode 10: the bird. A boat flips on a flat sea, and a heron stands next to it all night. No choice cards: the clue is in plain sight from second 3, and the word that gives it away is 'standing'."""
import sys
from assets_sea import *
from assets_camp import bubble

PLAN = [('hook', 0, .34), ('calm', .08, .42), ('lost', .10, .36), ('title', .08, .42), ('top', .10, .30), ('shore', .12, .34), ('flare', .12, .36), ('night', .14, .60), ('ship', .14, 1.35), ('sun', .16, .30), ('wait', .12, .55), ('laugh', .10, .66), ('end', .10, 2.45)]
L, TOTAL = timeline('ep10', PLAN)
CH = caption_chunks(L)
hook, calm, lost, title, top_, shore, flar, night, ship_, sun, wait, laugh, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and ch['t0'] > hook.at(9) - .10 or ch['key'] == 'shore' and shore.at(7) - .1 < ch['t0'] < shore.at(12) - .1 or ch['key'] == 'flare' and flar.at(9) - .1 < ch['t0'] < flar.at(13) - .1: ch['col'] = EMBER
M0, M1 = 1301, 1848      # 9:41 PM to sunrise at 6:48
minute = clock([(0, 1301), (lost.t0, 1301), (title.t0, 1303), (top_.t0, 1304), (shore.t0, 1308), (flar.t0, 1312), (night.t0 - .34, 1316), (night.t0 + .02, 1440), (night.at(1) - .22, 1441), (night.at(1) - .02, 1500), (night.at(3) - .22, 1501), (night.at(3) - .02, 1560), (night.at(9), 1563), (ship_.t0 - .34, 1570), (ship_.t0 + .02, 1760), (ship_.t1 + 1.2, 1763), (sun.t0 - .36, 1766), (sun.t0 + .04, 1848), (TOTAL, 1851)])
def dim(c, a, col=(.02, .02, .09)): wash(c, col, a)
STAR = calm.at(1) + .35      # when the star falls
def redflash(c, u):
    if 0 < u < .16: wash(c, (1, .2, .2), .26 * (1 - u / .16))

# ---------------- it flips ----------------
def dome(c, x, yw, w, h, t):
    """The flat sea lifts, and something dark is in it."""
    if h < 2: return
    c.new_path(); c.move_to(x - w, yw + 4); c.curve_to(x - w * .52, yw + 2, x - w * .46, yw - h, x, yw - h); c.curve_to(x + w * .46, yw - h, x + w * .52, yw + 2, x + w, yw + 4); c.line_to(x + w, yw + 60); c.line_to(x - w, yw + 60); c.close_path(); lgrad(c, 0, yw - h, 0, yw + 60, ((0, '6A6FE6'), (.5, '2C3192'), (1, '1E2272', 0))); c.fill()
    soft(c, x, yw - h * .10, w * .66, h * .70, (.01, .01, .07), .92); c.new_path(); c.move_to(x - w, yw + 4); c.curve_to(x - w * .52, yw + 2, x - w * .46, yw - h, x, yw - h); c.curve_to(x + w * .46, yw - h, x + w * .52, yw + 2, x + w, yw + 4); c.set_source_rgb(*mix(SPARK, (1, 1, 1), .35)); c.set_line_width(8); c.stroke()
def s_flip(c, t, u, d):
    """The first frame is already too late."""
    a = hook.at(2) - .16; k = ease(ramp(t, a, a + .52)); yw = 1040; h = 215 * ease(ramp(u, -.35, a + .10)) * (1 - ease(ramp(t, a + .22, a + .80))); fall = ramp(t, a + .28, a + .74); rot = lerp(-.24 - .10 * math.sin(u * 7), math.pi, k); lift = 190 * math.sin(math.pi * ramp(t, a - .06, a + .74)); x = 520; hit = a + .74
    with Cam(c, 1.02 + .05 * u / d, CX, 960, 5 * noise(t * 9), shake(t, hit, 26) + shake(t, a, 12)):
        bg(c); glints(c, t); dome(c, x + 30, yw, 540, h, t); by = lerp(yw - h - lift - 20, yw - .088 * 700, ease(fall))
        if k < .10: mirror(c, yw + 20, lambda c: skiff(c, x, by, 700, rot, .8), .22, 300)
        def rod(c, x0, y0, an, L_=520): x1, y1 = x0 + math.cos(an) * L_, y0 + math.sin(an) * L_; line(c, [(x0, y0), (x1, y1)], 16, INK); line(c, [(x0, y0), (x1, y1)], 7, rgb('D9A05B')); return x1, y1
        v = max(0, t - a - .10); fx, fy, sp = x - 40 + 480 * v, 600 - 640 * v + 1290 * v * v, 5.4 * v
        c.save(); c.translate(x, by); c.rotate(rot); c.translate(-x, -by)
        if v <= 0: c.save(); c.rectangle(x - 500, by - 900, 1000, 792); c.clip(); bustv(c, x - 60, by - 215, 74, t, hands=((-1.5, .6 + .2 * math.sin(t * 20)), (1.6, .2 + .2 * math.sin(t * 20 + 1))), mood='shock', look=(.2, 1.2), lit=.95); c.restore(); rod(c, x + 62, by - 196, -.70)
        c.restore(); (skiff(c, x, by, 700, rot, .92) if t < hit else hull(c, x, yw, 700, t, .92, sub=.26))
        if v > 0 and fy < yw + 60:
            rod(c, x + 250 + 330 * v, 480 - 700 * v + 1300 * v * v, -.7 + 5 * v, 420); c.save(); c.translate(fx, fy); c.rotate(sp); herov(c, 0, 170, 380, lit=.95, mood='shock', look=(0, .6), hands=((-.25, -.10), (.25, -.06)), feet=((-.22, -.04), (.20, .02))); c.restore()
        splash(c, x, yw + 6, t - hit, 1.35, 4, n=8, wide=1.4); splash(c, 905, yw + 30, t - a - .98, .7, 9)
        for i in range(12): q = ramp(t, a, a + .75); R = random.Random(i); px, py = x + R.uniform(-330, 330) * (1 + q), yw - h - R.uniform(0, 420) * math.sin(math.pi * q); (oval(c, px, py, 11, 15), fill_stroke(c, rgb('BFD0FF'), 8)) if .05 < q < .95 else None
    vignette(c, .5)
def s_miles(c, t, u, d):
    """Nothing in any direction."""
    k = ease(u / d)
    with Cam(c, 1.34 - .30 * k, 540, 990):
        bg(c, 'night', 470); glints(c, t, 470, 50); yw = 1010; rings(c, 540, yw, t, 330, 4, .8, 2.0, .20); sparkle(c, 540, yw, t, 240, 26); mirror(c, yw, lambda c: hull(c, 540, yw, 250, t, .9, sub=0), .4, 200); hull(c, 540, yw, 250, t, .95)
        x = lerp(742, 700, k); soft(c, x, yw + 18, 70, 18, SPARK, .6); c.save(); c.rectangle(0, 0, W, yw + 14); c.clip(); y = yw - 14 + 5 * math.sin(t * 9); head(c, x, y, 30, mood='scared', look=(-1, -.2), halo=False); c.restore(); [line(c, [(x - 20 * q, yw + 6), (x - 54 * q, yw - 26 - 14 * math.sin(t * 11 + q))], 15, INK) or line(c, [(x - 20 * q, yw + 6), (x - 54 * q, yw - 26 - 14 * math.sin(t * 11 + q))], 8, TEAL) for q in (-1, 1)]
    vignette(c, .62)
def boat_and_bird(c, t, hx=300, yw=1110, hs=640, bx=790, bs=640, tod='night', lit=.85, him=None, over=None, bird=True, ref=.36, **b):
    """The picture this night keeps coming back to."""
    b.setdefault('halo', .75); b.setdefault('eye', .25); by = yw + 18
    mirror(c, yw, lambda c: hull(c, hx, yw, hs, t, lit * .8, sub=0), ref, 260); (mirror(c, by, lambda c: heron(c, bx, by, bs, t, -1, lit, **{**b, 'halo': 0}), ref, bs * .95) if bird else None)
    if him: c.save(); c.rectangle(-600, -600, W + 1200, yw + 600); c.clip(); him(c, yw - HULL_TOP * hs); c.restore()
    hull(c, hx, yw, hs, t, lit); over(c, yw - HULL_TOP * hs) if over else None
    if bird: rings(c, bx, by, t, bs * .20, 3, .75); heron(c, bx, by, bs, t, -1, lit, **b)
def s_bird(c, t, u, d):
    """Keep your eye on it."""
    a = hook.at(11) - .05; z = ease(ramp(t, a, hook.at(14) + .15)); up = out_back(ramp(u, .0, .32), 1.3)
    with Cam(c, lerp(1.0, 1.52, z), lerp(CX, 790, z), lerp(960, 640, z), lerp(0, -170, z), lerp(0, 70, z)):
        bg(c); glints(c, t); bx, by_ = 790, 1128; px, py = 250, lerp(1090, 900, up)
        def him(c, top): bustv(c, px, py, 92, t, hands=((-1.35, 1.35), (1.9, .55)), front=(False, False), shiver=.7, wet=1, lit=.92, mood='scared', look=(1.3, -.7))
        def over(c, top): c.arc(px - 128, top + 4, 30, 0, 2 * math.pi); fill_stroke(c, nt(EMBER, .92), 11); torch(c, px + 196, py + 34, 150, -.86, 1, 620, .17); c.arc(px + 178, py + 60, 30, 0, 2 * math.pi); fill_stroke(c, nt(EMBER, .92), 11); drops(c, px, top + 40, 90, t, 6)
        boat_and_bird(c, t, 250, 1110, 640, bx, 660, him=him, over=over, halo=1.0, eye=.35 + .5 * z, blink=1 if .62 < u < .74 else 0)
    vignette(c, .55)

# ---------------- no wind, no waves ----------------
def windy(c, x, y): [line(c, [(x - 26, y - 14 + 14 * i), (x + (24, 34, 16)[i], y - 14 + 14 * i)], 7, PAPER) for i in range(3)]
def wavy(c, x, y): [line(c, [(x - 32 + 8 * j, y - 8 + 18 * i + 7 * math.sin(j * 1.57)) for j in range(9)], 7, PAPER) for i in range(2)]
def s_calm(c, t, u, d):
    """A sea like glass."""
    with Cam(c, 1.0 + .06 * u / d, 540, 1000):
        bg(c); glints(c, t, n=20); q = ramp(t, STAR, STAR + .62)
        if 0 < q < 1: [lgrad(c, x1, 0, x0, 0, ((0, (1, 1, 1), 0), (1, (1, 1, 1), al * math.sin(math.pi * q) ** .5))) or (c.set_line_width(w), c.set_line_cap(cairo.LINE_CAP_ROUND), c.move_to(x1, m_(y1)), c.line_to(x0, m_(y0)), c.stroke()) for al, w, m_ in ((1, 7, lambda y: y), (.35, 6, lambda y: 1600 - y)) for x0, y0 in ((lerp(1010, 250, q), lerp(330, 640, q)),) for x1, y1 in ((x0 + 250, y0 - 102),)]
        boat_and_bird(c, t, 430, 1050, 380, 770, 380, him=None, over=lambda c, top: sitv(c, 420, top + 6, 230, t, mood='scared', look=(1, -.1), lit=.92, blink=1 if 1.0 < u < 1.12 else 0), ref=.55, halo=.9)
    pill(c, '0 MPH', 330, 420, 66, out_back((t - calm.at(2)) / .28, 1.8), icon=windy); pill(c, '0 FEET', 750, 420, 66, out_back((t - calm.at(4)) / .28, 1.8), icon=wavy); vignette(c, .5)
def s_shrug(c, t, u, d):
    """The bird knows nothing about it."""
    a = calm.at(8) - .04; k = out_back(ramp(t, calm.at(6), calm.at(6) + .28), 1.5); g = ease(ramp(t, a + .22, a + .40)); away = t > a + .52
    with Cam(c, punch(u, .05) + .04 * u / d, CX, 860):
        bg(c, 'night', 760); glints(c, t, 760); boat_and_bird(c, t, 300, 1330, 960, 880, 800, halo=.8, turn=-1 if away else 1, look=(0, 0) if away else (.3, .4), tilt=-.10 if away else .06, eye=.3,
            him=lambda c, top: bustv(c, 380, 790, 142, t, hands=((lerp(-1.1, -2.25, k), lerp(2.6, 1.15, k)), (lerp(1.1, 2.25, k), lerp(2.6, 1.15, k))), bends=(-1, 1), lit=.96, wet=1, mood='shock' if t < a else 'calm', look=(lerp(0, 1.4, g), lerp(0, -.2, g)), tilt=.08 * math.sin(u * 3), blink=1 if a + .9 < t < a + 1.0 else 0))
    vignette(c, .5)
def s_radio(c, t, u, d):
    """It still works. That is the sad part."""
    k = out_back(ramp(t, lost.at(1), lost.at(1) + .30), 1.4); wob = 3 * math.sin(t * 13)
    with Cam(c, punch(u, .05) + .05 * u / d, 520, 960):
        bg(c, 'night', 700); glints(c, t, 700); yw = 1000
        def him(c, top): herov(c, 330, top + 22, 520, lit=.94, lean=1.36, crouch=1.62, feet=((-.52, -.02), (-.44, .01)), hands=((.10, .11), (.20, .10)), mood='calm', look=(.4, .7), tilt=.34, blink=1 if .9 < u < 1.02 else 0)
        boat_and_bird(c, t, 430, yw, 820, 955, 600, over=him, halo=.7, look=(.2, .8), tilt=.10)
        bubbles(c, 860, 1200, t, 9, tall=190, size=16, spread=70, seed=3); bubble(c, 430, 1118 + wob, 700 * max(.02, k), 160 * max(.02, k), (400, 1000), 40); (text(c, 'CALM SEAS TONIGHT!', 430, 1140 + wob, 62, INK) if k > .7 else None)
    vignette(c, .5)
def s_phone(c, t, u, d):
    """Mom is typing."""
    k = ease(ramp(u, .0, d + .25)); x, y = lerp(560, 590, k), lerp(720, 860, k); s = lerp(.60, .20, k)
    with Cam(c, 1.0 + .05 * u / d, CX, 900):
        c.save(); c.translate(540, 900); c.scale(1.5, 1.5); c.translate(-540, -900); topsea(c, t, 1.0, .3, 540, 900, boat=False, bird=False); c.restore(); soft(c, x, y, 560 * s + 160, 560 * s + 160, rgb('9FC4FF'), .55 * (1 - .5 * k))
        def scr(c): c.set_source_rgb(*rgb('BFE0FF')); c.paint(); rr(c, -236, -210, 472, 270, 60); c.set_source_rgb(1, 1, 1); c.fill(); text(c, 'MOM', 0, -110, 88, rgb('3E74D6')); text(c, 'Having fun?', 0, 10, 70, INK)
        c.push_group(); phone(c, x, y, s, .28 + .35 * k, scr, 1.0); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(lerp(1, .55, k)); [ripples(c, 560, 690, t, 330, 3, .9, .75, 1.6, rgb('CFE4FF'))]; bubbles(c, x, y - 60, t, 10, tall=300, size=18, spread=60, seed=8, speed=.8)
        q = ease(ramp(u, .0, .28)); hx, hy = lerp(120, 330, q), lerp(1500, 960, q) + 26 * math.sin(t * 12); sleeve(c, (40, 1640), (hx, hy), 190, 1, nt(TEAL, .95), nt(EMBER, .95))
        heron_head(c, lerp(1290, 1010, ease(ramp(u, .15, .55))), 470, 92, -1, (.4, 1.2), lit=.9, tilt=-.72, eye=.4)
    vignette(c, .58)
def s_title(c, t, u, d):
    """Look closely at the water."""
    topsea(c, t, 1.42 - .30 * ease(u / d), -.08 + .10 * u / d, CX, 1180, face_=.075 + .035 * ease(u / d), bs=250); lgrad(c, 0, 360, 0, 1010, ((0, '060826', 0), (.25, '060826', .42), (.8, '060826', .42), (1, '060826', 0))); c.rectangle(0, 360, W, 650); c.fill()
    with Cam(c, .97, CX, 690): title_words(c, u, 690)
    vignette(c, .6)

# ---------------- get on top ----------------
def s_water(c, t, u, d):
    """He hangs on the edge, and the sea is cold."""
    yw = 1010; y = 800 + 16 * math.sin(t * 5)
    with Cam(c, punch(u, .05) + .06 * u / d, 480, 860, 4 * noise(t * 13)):
        bg(c, 'night', 700); glints(c, t, 700); hull(c, 800, yw - 30, 1000, t, .9)
        c.push_group(); bustv(c, 400, y, 128, t, hands=((-1.8, 1.75 + .2 * math.sin(t * 6)), (2.05, -.10)), bends=(-1, -1), shiver=1, blue=.8, wet=1, mood='cold', look=(1.1, -.6)); g = c.pop_group(); c.save(); c.rectangle(-300, -300, W + 600, yw + 330); c.clip(); c.set_source(g); c.paint(); c.restore(); c.save(); c.rectangle(-300, yw + 30, W + 600, H); c.clip(); m = cairo.LinearGradient(0, yw + 30, 0, yw + 190); m.add_color_stop_rgba(0, 0, 0, 0, .5); m.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.mask(m); c.restore()
        rings(c, 400, yw + 34, t, 250, 3, .8, 1.5, .18); sparkle(c, 400, yw + 40, t, 260, 24); line(c, [(210 + i * 24, yw + 30 + 5 * math.sin(i * 1.3 + t * 6)) for i in range(17)], 8, mix(SPARK, (1, 1, 1), .4), .9); breath(c, 420, y + 70, 96, t, 1.0, .7)
    vignette(c, .55)
def s_ontop(c, t, u, d):
    """Up he goes."""
    k = ease(ramp(u, .02, .42)); up = out_back(ramp(u, .46, .74), 1.4); yw = 1100
    with Cam(c, punch(u, .04) + .04 * u / d, 540, 900, 0, shake(t, top_.at(5) + .42, 12)):
        bg(c); glints(c, t)
        def him(c, top):
            if up < .05: herov(c, lerp(250, 520, k), lerp(top + 190, top + 24, k), 520, lit=.95, lean=1.30, crouch=1.6, feet=((-.50, .06 + .10 * math.sin(t * 24)), (-.42, .05 - .10 * math.sin(t * 24))), hands=((.18, .02), (.26, .06)), mood='scared', look=(1, 0))
            else: sitv(c, 470, top + 8 - 60 * (1 - up), 400, t, hands=((-1.7, .3), (1.7, .3)) if u < 1.25 else None, mood='happy' if u < 1.3 else 'calm', look=(0, 0), lit=.96); drops(c, 470, top - 140, 100, t, 8)
        boat_and_bird(c, t, 460, yw, 820, 950, 620, over=him, halo=.7, look=(.3, .3)); splash(c, 180, yw + 20, u - .02, .8, 5)
    tick_(c, 760, 610, 64, u - .82); vignette(c, .5)
def flame_(c, x, y, s, t, a=1.0):
    for q, col in ((1.0, 'FF6438'), (.62, 'FFC23D'), (.30, 'FFF3C0')): w = s * .42 * q; h = s * q * (1 + .08 * math.sin(t * 14 + q * 5)); c.new_path(); c.move_to(x, y - h); c.curve_to(x + w * .4, y - h * .62, x + w * 1.25, y - h * .45, x + w, y - h * .12); c.curve_to(x + w * .8, y + h * .12, x - w * .8, y + h * .12, x - w, y - h * .12); c.curve_to(x - w * 1.25, y - h * .45, x - w * .25, y - h * .55, x, y - h); c.close_path(); (fill_stroke(c, rgb(col), s * .09) if q == 1 else fillc(c, col, a))
def heat_tube(c, x, y0, y1, v, t, w=74):
    """How much heat is left."""
    rr(c, x - w / 2, y0, w, y1 - y0, w / 2); fill_stroke(c, rgb('0B0E33'), 15, INK); h = (y1 - y0 - 24) * clamp(v); c.save(); rr(c, x - w / 2 + 11, y0 + 11, w - 22, y1 - y0 - 22, w / 2 - 11); c.clip(); lgrad(c, 0, y1, 0, y0, ((0, '3F8CFF'), (.35, 'FF7A3D'), (1, 'FFD23F'))); c.rectangle(x - w, y1 - 12 - h, 2 * w, h + 20); c.fill(); c.rectangle(x - w / 2 + 18, y0, 10, y1 - y0); fillc(c, (1, 1, 1), .28); c.restore(); rr(c, x - w / 2, y0, w, y1 - y0, w / 2); c.set_source_rgb(*PAPER); c.set_line_width(7); c.stroke(); flame_(c, x, y1 + 66, 92, t)
def s_heat(c, t, u, d):
    """Same man, same minute."""
    a = top_.at(9) - .1; k = ramp(t, a, top_.t1 + .10); zz = (1.0 - .88 * k ** .8, 1.0 - .16 * k); slide = out_cubic(ramp(u, 0, .30))
    for i in (0, 1):
        x0 = 540 * i; c.save(); c.rectangle(x0, 0, 540, H); c.clip(); c.translate((-1, 1)[i] * 560 * (1 - slide), 0); cx = x0 + 232 if i == 0 else x0 + 330
        if i == 0:
            c.save(); c.translate(-300, 0); bg(c, 'night', 520); c.restore(); y = 800 + 10 * math.sin(t * 5); bustv(c, cx, y, 118, t, hands=((-1.5, 2.6), (1.5, 2.6)), shiver=.4 + k, blue=.95 * k, mood='cold', look=(.5, .1)); lgrad(c, 0, 960, 0, H, ((0, '3E6FE0', .80), (.3, '16206E', .94), (1, '0A0D3A'))); c.rectangle(x0 - 20, 960, 580, H); c.fill(); line(c, [(x0 - 20 + 30 * j, 960 + 6 * math.sin(j * 1.2 + t * 6)) for j in range(20)], 9, mix(SPARK, (1, 1, 1), .4))
            for j in range(9): v = (t * 1.1 + j / 9) % 1; an = -2.6 + j * .26; glow(c, cx + math.cos(an) * (130 + 260 * v), 1010 - math.sin(an) * (40 + 330 * v), 92 * (1 - .4 * v), rgb('FF7A3A'), .95 * (1 - v) * clamp(v * 6) * (1 - .75 * k))
        else:
            bg(c, 'night', 900, dx=300); c.save(); c.rectangle(x0 - 40, -50, 700, 1200); c.clip(); bustv(c, cx, 800, 118, t, hands=((-1.5, 2.6), (1.5, 2.6)), mood='calm', look=(-1.0, .1), blink=1 if .9 < u < 1.0 else 0); c.restore(); hull(c, cx, 1190, 820, t, .95)
            for j in range(3): v = (t * .45 + j / 3) % 1; glow(c, cx - 120 + 120 * j, 650 - 190 * v, 60 * (1 - .4 * v), rgb('FF7A3A'), .5 * (1 - v) * clamp(v * 6))
        heat_tube(c, x0 + (440 if i == 0 else 96), 470, 830, zz[i], t); c.restore()
    rr(c, 529, -20, 22, H + 40, 4); fill_stroke(c, PAPER, 14); pill(c, 'WATER', 232, 376, 62, out_back(u / .3 - .3, 1.7), rgb('1E3FA8')); pill(c, 'AIR', 850, 376, 62, out_back(u / .3 - .6, 1.7), rgb('B5481F')); vignette(c, .42)

# ---------------- the lights ----------------
def s_shore(c, t, u, d):
    """So close. And the bird only looks at him."""
    a = shore.at(8) - .04; k = ease(ramp(u, .1, .5)); no = t > a
    with Cam(c, 1.0 + .10 * ease(u / d), 540, 800, 0, shake(t, a, 13)):
        bg(c, 'night', 830); soft(c, 600, 828, 460, 60, rgb('FFC27A'), .38); coast(c, 830, t, 160, 1040, 1.5); glints(c, t, 830); boat_and_bird(c, t, 270, 1400, 1000, 930, 600, halo=.6, look=(.2, .1), lit=.85, him=lambda c, top: backv(c, 320, 890, 120, t, hands=((-1.25, 3.0), (lerp(1.2, 1.60, k), lerp(3.0, -.05, k))), bends=(1, 1), lit=.92, tilt=.10 if not no else 0)); cross_(c, 640, 740, 128, t - a)
    redflash(c, t - a); vignette(c, .5)
def s_far(c, t, u, d):
    """It keeps its distance."""
    k = ease(ramp(t, shore.at(12), shore.at(16) + .30)); n = min(7, 1 + int(6.99 * k)); sc = lerp(1.9, .42, k); f = (6.99 * k) % 1 if 0 < k < 1 else 1
    with Cam(c, 1.0 + .05 * k, 540, 900):
        bg(c, 'night', 800); soft(c, 540, 798, 520 * sc, 50, rgb('FFC27A'), .36); coast(c, 800, t, 540 - 520 * sc, 540 + 520 * sc, 1.5 * sc); glints(c, t, 800); m = 9
        for i in range(m): v = ((i / m) + (1 - k) * .9) % 1 ** 1; yy = 812 + 560 * (i / m) ** 1.7; line(c, [(540 - 9 - 26 * i / m, yy), (540 + 9 + 26 * i / m, yy)], 3 + 9 * i / m, SUN, .75)
        x = 540 + 8 * math.sin(t * 5); yw = 1130; soft(c, x, yw + 10, 190, 40, SPARK, .6); c.save(); c.rectangle(0, 0, W, yw + 18); c.clip(); head(c, x, yw - 38 + 7 * math.sin(t * 12), 74, face=False, halo=False); c.restore()
        for q in (-1, 1): an = t * 9 + (0 if q > 0 else math.pi); hx, hy = x + q * (130 + 26 * math.cos(an)), yw - 30 - 70 * max(0, math.sin(an)); line(c, [(x + q * 60, yw + 16), (hx, hy)], 40, INK); line(c, [(x + q * 60, yw + 16), (hx, hy)], 25, nt(TEAL, .9)); c.arc(hx, hy, 24, 0, 2 * math.pi); fill_stroke(c, nt(EMBER, .9), 10); splash(c, hx, yw + 14, ((t * 1.43 + (.5 if q > 0 else 0)) % 1) * .6, .34, 6 + q, n=4, dur=.6)
    with Cam(c, 1 + .16 * (1 - f), CX, 520): text(c, f'{n} MILE' + ('S' if n > 1 else ''), CX, 560, 150, SUN if n < 7 else EMBER, stroke=19)
    vignette(c, .5)
def s_spot(c, t, u, d):
    """From the helicopter."""
    a, b = shore.at(25) - .1, shore.at(26) - .06; m = ease(ramp(t, b - .10, b + .42)); bx, by, hx, hy = 640, 760, 300, 1010; x, y = lerp(bx, hx, m), lerp(by, hy, m); x += 10 * math.sin(t * 2); r = lerp(330, 300, m)
    with Cam(c, 1.0 + .04 * u / d, CX, 860):
        topsea(c, t * .8, 1.0, .5, 540, 860, boat=False, bird=False); rings(c, bx, by, t, 380, 3, .5, 2.4, .8); tophull(c, bx, by, 500, .22, 1.0, False, t); topbird(c, bx - 290, by + 130, 92, -.6, 1.0, t)
        rings(c, hx, hy, t, 70, 3, .8, 1.4, .8); c.arc(hx, hy, 17, 0, 2 * math.pi); fill_stroke(c, EMBER, 6); c.new_path(); c.arc(hx + 8, hy, 17, -.9, .9); c.close_path(); fill_stroke(c, mix(EMBER, INK, .2), 5)
        spot(c, x, y, r, .80, .10, (.01, .01, .06), .12); c.arc(x, y, r * .955, 0, 2 * math.pi); c.set_source_rgba(1, .98, .86, .55); c.set_line_width(7); c.stroke(); tick_(c, bx + 210, by - 210, 66, t - a) if m < .5 else None
    pill(c, 'BOAT', 640, 430, 66, out_back((t - shore.at(19)) / .28, 1.7) * (1 - m), rgb('1E3FA8'))
    if m > .4: q = out_back((t - b - .22) / .28, 1.7); pill(c, 'YOUR HEAD', 330, 660, 60, q, rgb('B5481F')); (line(c, [(318, 726), (304, 940)], 20, INK), line(c, [(318, 726), (304, 940)], 9, PAPER), poly(c, [(276, 930), (330, 936), (301, 980)]), fill_stroke(c, PAPER, 8)) if q > .6 else None
    vignette(c, .5)

# ---------------- one flare ----------------
def s_one(c, t, u, d):
    """One. The bird is interested."""
    a = flar.at(5) - .05; k = out_back(ramp(t, flar.at(2) - .1, flar.at(2) + .2), 1.4); lean = ease(ramp(t, a - .1, a + .7)); fx, fy = 690, lerp(1180, 700, clamp(k))
    with Cam(c, punch(u, .05) + .05 * u / d, 560, 830):
        bg(c, 'night', 780); glints(c, t, 780); c.save(); c.rectangle(-300, -300, W + 600, 1720); c.clip(); bustv(c, 330, 820, 138, t, hands=((-1.0, 3.0), ((fx - 330) / 138, (fy + 60 - 820) / 138)), front=(True, False), lit=.96, mood='calm', look=(1.2, -.5 + .3 * lean)); c.restore(); hull(c, 360, 1440, 1000, t, .88)
        if t > a: p = clamp((t - a - .1) / (flar.t1 - a)); c.arc(fx, fy - 60, 236, 0, 2 * math.pi); c.set_source_rgba(*INK, .75); c.fill_preserve(); c.set_line_width(14); c.stroke(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.new_path(); c.arc(fx, fy - 60, 208, -math.pi / 2, -math.pi / 2 + 2 * math.pi * max(.001, 1 - ramp(t, flar.at(6), flar.at(9)))); c.set_source_rgb(*SUN); c.set_line_width(24); c.stroke()
        flare(c, fx, fy, 300, .06 * math.sin(t * 3)); c.arc(fx, fy + 48, 44, 0, 2 * math.pi); fill_stroke(c, EMBER, 14)
        if t > a: text(c, mmss_(60 * (1 - ramp(t, flar.at(6), flar.at(9)))), fx, fy - 196, 76, PAPER, stroke=12)
        hx = lerp(1360, 1000, lean); P_ = _bz([(hx + 60, 1560), (hx + 190, 1330), (hx + 150, 1130), (hx + 40, 1010)]); line(c, P_, 104, INK); line(c, P_, 80, nt(HL, .85)); heron_head(c, hx, 965 + 10 * math.sin(t * 1.6), 104, -1, (.4, -.6), lit=.92, tilt=-.30, eye=.5)
    vignette(c, .5)
def mmss_(v): v = max(0, int(math.ceil(v))); return f'{v // 60}:{v % 60:02d}'
def s_look(c, t, u, d):
    """Nobody. Nobody. Nobody. The bird."""
    a = flar.at(14) - .08; k = ease(ramp(u, .1, a - (t - u) + .1)); dx = lerp(260, -760, k); near = t > a; z = out_back(ramp(t, a, a + .24), 1.3)
    no = t < flar.at(13) - .06
    c.save(); c.translate(dx, 0); bg(c, 'night', 780, dx=-210); c.restore(); c.save(); c.translate(dx * 1.2 + 500, 0); glints(c, t, 780, 60); c.restore()
    if near: soft(c, 560, 800, 620, 520, rgb('CFE0FF'), .30); heron_head(c, 690 + 12 * math.sin(t * 2), 800, 300 * max(.05, z), -1, (0, 0), lit=.95, tilt=.05 * math.sin(t * 3), eye=.6, blink=1 if a + .85 < t < a + .97 else 0)
    else: text(c, 'NOBODY', 540, 640, 96, PAPER, stroke=13) if .5 < u and int(u * 2.4) % 2 == 0 else None
    c.push_group(); c.rectangle(-60, -60, W + 120, H + 120); c.set_source_rgb(*rgb('0B0E33')); c.fill()
    for wd, cc in ((124, INK), (96, nt(EMBER, .9))): [(c.arc(540 + q * 172, 770, 290, 0, 2 * math.pi), c.set_source_rgb(*cc), c.set_line_width(wd), c.stroke()) for q in (-1, 1)]
    for q in (-1, 1): line(c, [(540 + q * 330, 1130), (540 + q * 470, H + 60)], 250, INK); line(c, [(540 + q * 330, 1130), (540 + q * 470, H + 60)], 210, nt(TEAL, .85)); line(c, [(540 + q * 236, 1096), (540 + q * 420, 1056)], 96, INK); line(c, [(540 + q * 236, 1096), (540 + q * 420, 1056)], 66, nt(PAPER, .9))
    c.set_operator(cairo.OPERATOR_DEST_OUT); [(c.arc(540 + q * 172, 770, 250, 0, 2 * math.pi), c.fill()) for q in (-1, 1)]; c.set_operator(cairo.OPERATOR_OVER); g = c.pop_group(); c.set_source(g); c.paint(); vignette(c, .45)

# ---------------- the long night ----------------
NB = dict(hx=330, yw=1110, hs=660, bx=800, bs=640)
def s_mid(c, t, u, d):
    with Cam(c, 1.0, CX, 960):
        bg(c, 'late'); glints(c, t, n=20); boat_and_bird(c, 0, tod='late', **NB, over=lambda c, top: (sitv(c, 300, top + 8, 390, t, hands=(None, (1.55, 1.50)), lit=.94, mood='calm', look=(1.3, -.6)), torch(c, 478, top - 212, 130, -.62, 1, 520, .15)))
    vignette(c, .52)
def s_oneam(c, t, u, d):
    with Cam(c, 1.0, CX, 960):
        bg(c, 'late'); glints(c, t + 3, n=20); boat_and_bird(c, 0, tod='late', **NB, over=lambda c, top: herov(c, 430, top + 10, 540, lit=.94, lean=.13, hands=((-.17, .10), (.13, .14)), feet=((-.10, 0), (.10, 0)), mood='shock', look=(1.3, .1)))
        [oval(c, 392 - 20 * i, 440 + 40 * i, 8, 13, -.3) or fill_stroke(c, rgb('9FD8FF'), 6) for i in (0, 1)]
    vignette(c, .52)
def s_twoam(c, t, u, d):
    with Cam(c, 1.0, CX, 960):
        bg(c, 'late'); glints(c, t + 6, n=20); w = .05 * math.sin(t * 8); boat_and_bird(c, 0, tod='late', **NB, over=lambda c, top: herov(c, 330 + 200 * w * .3, top + 12, 500, lit=.94, lean=w, feet=((-.01, 0), (.13, -.20)), hands=((-.27, -.02 + w), (.27, .0 - w)), mood='smug', look=(1.2, -.3)))
    vignette(c, .52)
def s_trails(c, t, u, d):
    """Hours of sky go round it."""
    k = ease(u / d); yw = 1150
    with Cam(c, 1.0 + .14 * k, 560, 800):
        vgrad(c, [(0, '040518'), (.45, '0C1142'), (1, '30327F')], 0, 830); c.rectangle(-200, 820, W + 400, H); lgrad(c, 0, 820, 0, H, ((0, '30327F'), (.2, '171B5C'), (1, '05071F'))); c.fill(); [trails(c, 560, 470, t, .25 + 1.25 * k, 1.0, 230, hz=824, seed=sd) for sd in (9, 10)]; c.save(); c.translate(0, 1648); c.scale(1, -1); trails(c, 560, 470, t, .25 + 1.25 * k, .22, 120, hz=824); c.restore(); soft(c, 560, 822, 800, 50, rgb('5A58B0'), .6); glints(c, t, 830, 20)
        mirror(c, yw, lambda c: heron(c, 640, yw, 780, 0, -1, .55), .40, 700); rings(c, 640, yw, t, 150, 3, .8); heron(c, 640, yw, 780, 0, -1, .80, halo=.9, eye=.55, pupil=.36);
    vignette(c, .58)

# ---------------- the engine ----------------
def s_engine(c, t, u, d):
    """Somebody."""
    a = ship_.at(5) - .10; hear = ease(ramp(t, ship_.at(2), ship_.at(2) + .3)); sx = lerp(700, 770, u / d)
    with Cam(c, 1.0 + .10 * ease(u / d), 700, 820):
        bg(c, 'late', 800); glints(c, t, 800); ship(c, sx, 802, 235, t, 0); soft(c, sx, 830, 120, 16, SUN, .5); [(c.new_path(), c.arc(sx - 20, 740, 70 + 60 * i + 60 * ((t * 1.6) % 1), -2.4, -.75), c.set_source_rgba(*PAPER, .75 * (1 - ((i + (t * 1.6) % 1) / 3))), c.set_line_width(9), c.stroke()) for i in range(3)] if t > a else None
        boat_and_bird(c, t, 270, 1390, 960, 940, 560, halo=.6, turn=-1 if t > a + .1 else 1, look=(.4, .1), eye=.5, lit=.84, him=lambda c, top: bustv(c, 320, 880, 126, t, hands=((-1.0, 3.0), (lerp(1.0, 1.34, hear), lerp(3.0, .10, hear))), bends=(1, 1), lit=.94, mood='calm' if t < a else 'shock', look=(1.2, -.2)))
    vignette(c, .52)
def s_light(c, t, u, d):
    """Now."""
    a = ship_.at(8) - .02; on = ease(ramp(t, a, a + .10)); f = max(0, 1 - (t - a) / .22) if t > a else 0
    with Cam(c, punch(u, .05) + .05 * u / d, 560, 830, 5 * noise(t * 15) * on, shake(t, a, 16)):
        bg(c, 'late', 800); (c.push_group(), bg(c, 'red', 800), c.set_source(c.pop_group()), c.paint_with_alpha(on)) if on > 0 else None; c.save(); c.rectangle(-300, -300, W + 600, 1740); c.clip(); bustv(c, 400, 860, 146, t, hands=((-1.0, 3.0), (1.95, -1.05)), front=(True, False), lit=1.0 if on > .5 else .9, mood='scared' if t < a else 'happy', look=(1.1, -1.0)); c.restore(); hull(c, 420, 1460, 1000, t, .88); fx, fy = 690, 660; flare(c, fx, fy, 270, .12, on, t); c.arc(fx - 4, fy + 46, 46, 0, 2 * math.pi); fill_stroke(c, EMBER, 14)
        wash(c, (1, .12, .18), .15 * on)
    wash(c, (1, .75, .75), .8 * f); vignette(c, .5)
def s_red(c, t, u, d):
    """The ship turns. And for a second the water is not dark any more."""
    n = ease(ramp(u, .15, .95)); yw = 1130
    with Cam(c, 1.10 - .10 * ease(u / d), 540, 900):
        bg(c, 'red', 780); glints(c, t, 780, col=rgb('FFB3A8')); under_boat_shape(c, 540, 1420, 640, .25 * ease(ramp(u, .1, .5)), t); ship(c, 250, 782, 215, t, n, .15, n); soft(c, 250, 840, 60, 90, rgb('FFF6D2'), .5 * n)
        def him(c, top): herov(c, 470, top + 10, 400, lit=1.0, mood='happy', look=(-.8, -.4), hands=((-.24, -.10), (.17, -.24)), facing=-1); flare(c, 546, top - 330, 150, .15, 1, t); c.arc(542, top - 302, 20, 0, 2 * math.pi); fill_stroke(c, EMBER, 8)
        boat_and_bird(c, t, 470, yw, 620, 890, 520, over=him, lit=.72, halo=0, eye=.6, turn=-1, ref=.5); soft(c, 540, 760, 700, 500, rgb('FF3B4A'), .20)
    vignette(c, .55)

# ---------------- morning ----------------
def dawn_bg(c, t, hz=800, sx=770, sy=742, sunk=1.0, a=.10):
    bg(c, 'dawn', hz); glow(c, sx, sy, 620, rgb('FFE9A8'), .85 * sunk); glow(c, sx, sy, 230, (1, .97, .85), .85 * sunk); c.save(); c.rectangle(-300, -300, W + 600, hz + 300); c.clip(); c.arc(sx, sy, 76, 0, 2 * math.pi); fillc(c, 'FFF9E2', sunk)
    for i in range(18): q = i * math.pi / 9 + t * .06; poly(c, [(sx, sy), (sx + 1900 * math.cos(q), sy + 1900 * math.sin(q)), (sx + 1900 * math.cos(q + .16), sy + 1900 * math.sin(q + .16))]); fillc(c, SUN_L, a * sunk)
    c.restore(); R = random.Random(4)
    for i in range(26): v = R.random(); y = hz + 8 + 620 * v; w = (18 + 120 * v) * (.6 + .4 * math.sin(t * R.uniform(1, 3) + i)); line(c, [(sx - w + R.uniform(-30, 30) * v, y), (sx + w, y)], 4 + 9 * v, rgb('FFF6D8'), .62 * (1 - .7 * v) * sunk)
def s_sunup(c, t, u, d):
    """Gold."""
    g = ease(ramp(t, sun.at(1) - .1, sun.at(4) + .2)); ok = t > sun.at(5) - .05; j = abs(math.sin((t - sun.at(5)) * 6)) * 26 if ok else 0; yw = 1120
    with Cam(c, 1.12 - .10 * ease(u / d), 540, 900):
        dawn_bg(c, t, 800, 780, lerp(860, 730, g)); glints(c, t, 800, col=rgb('FFF0D0')); ship(c, lerp(120, 170, u / d), 804, 270, t, 0, .92)
        def him(c, top): herov(c, 440, top + 10 - j, 430, mood='happy' if ok else 'calm', look=(1, -.2), hands=((-.20, -.22), (.20, -.22)) if ok else ((-.15, .19), (.15, .19)))
        boat_and_bird(c, t, 440, yw, 660, 890, 560, over=him, lit=.98, halo=0, eye=.0, ref=.5); wash(c, (.10, .06, .25), .45 * (1 - g))
    vignette(c, .36)
def s_still(c, t, u, d):
    """From its head down to its feet."""
    k = ease(ramp(t, sun.at(9), sun.at(13) + .10)); yw = 1010
    with Cam(c, lerp(1.0, 1.08, k), 560, 960, 0, lerp(20, 30, k)):
        dawn_bg(c, t, 800, 300, 720); glints(c, t, 800, col=rgb('FFF0D0')); mirror(c, yw, lambda c: heron(c, 610, yw, 700, t, -1, .95), .60, 640, 1); rings(c, 610, yw, t, 170, 3, .9, 2.2, .22, rgb('FFF6DA')); heron(c, 610, yw, 700, t, -1, 1.0, blink=1 if .5 < u < .62 else 0)
    vignette(c, .36)
def s_wait(c, t, u, d):
    """Hold on."""
    a = wait.at(1) - .06; k = ease(ramp(t, a - .28, a - .02)); sh = t > a
    with Cam(c, punch(u, .06) + .12 * ease(u / d), 540, 800):
        dawn_bg(c, t, 860, 850, 760); bustv(c, 500, 800, 190, t, hands=((-1.0, 3.0), (.55, 1.05)), mood='calm' if not sh else 'shock', look=(1.4, lerp(-.4, 1.4, k)), tilt=lerp(.10, -.04, k), blink=1 if .12 < u < .22 else 0)
    vignette(c, .36)
def s_feet(c, t, u, d):
    """Two legs, and flat water."""
    yw = 940
    with Cam(c, 1.0 + .10 * ease(u / d), 540, 940):
        dawn_bg(c, t, 420, 220, 330, a=.05); glints(c, t, 420, 40, rgb('FFF0D0')); mirror(c, yw, lambda c: heron(c, 520, yw, 1900, 0, -1, .95), .55, 700); rings(c, 545, yw, t, 330, 4, 1.0, 2.0, .24, rgb('FFFBEA')); heron(c, 520, yw, 1900, 0, -1, 1.0)
    vignette(c, .40)
def s_two(c, t, u, d):
    """What he thinks is down there."""
    a = wait.at(7) - .08; yw, yb = 800, 1010; k = out_back(ramp(t, a, a + .3), 1.5); fp = ease(ramp(t, wait.at(11) - .10, wait.at(11) + .16))
    with Cam(c, punch(u, .05) + .04 * u / d, CX, 860):
        dawn_bg(c, t, 640, 860, 560); lgrad(c, 0, yw, 0, yb, ((0, 'BFF1E6', .92), (1, '5CC6D0', .96))); c.rectangle(-200, yw, W + 400, yb - yw + 60); c.fill(); P = [(-60 + 60 * i, yb + 14 * math.sin(i * .9)) for i in range(22)]; poly(c, P + [(1300, H + 40), (-100, H + 40)]); lgrad(c, 0, yb, 0, H, ((0, 'FFE3A6'), (.5, 'EDBB7A'), (1, 'C98A5E'))); c.fill()
        c.save(); c.set_dash([46, 26]); line(c, P, 13, INK); c.restore(); R = random.Random(3); [(oval(c, R.uniform(0, W), yb + 60 + 700 * R.random(), R.uniform(5, 13), R.uniform(3, 6)), fillc(c, 'B9784E', .5)) for _ in range(60)]; starfish(c, 150, yb + 46, 52, .3); crab(c, 640, yb + 40, 84, t, 1); starfish(c, 900, yb + 110, 38, 1.1, 'F2578A')
        heron(c, 865, yb - 4, 700, t, -1, 1.0, long_=0); top = yw - HULL_TOP * 620; sitv(c, 330, top + 8, 330, t, hands=(None, None) if fp < .1 else ((-1.6, 2.2), (lerp(1.2, .20, fp), lerp(2.0, .02, fp))), mood='sad' if fp > .1 else 'shock', look=(1, 1), tilt=.10 * fp); hull(c, 330, yw, 620, t, 1.0, sub=.42)
        line(c, [(-40 + 60 * i, yw + 5 * math.sin(i + t * 3)) for i in range(21)], 9, (1, 1, 1), .85); ruler(c, 716, yw, yb - 8, '', k)
        with Cam(c, max(.02, k), 540, 910): text(c, '2 FT', 560, 936, 104, SUN, stroke=16)
    vignette(c, .34)
def s_laugh(c, t, u, d):
    """Oops."""
    a = laugh.at(5) - .02; hit = a + .52; ro = .07 * math.sin(t * 17); yw = 1110; v = ramp(t, a, hit)
    with Cam(c, punch(u, .04) + .05 * u / d, 540, 900):
        dawn_bg(c, t, 800, 250, 720); glints(c, t, 800, col=rgb('FFF0D0'))
        def him(c, top): sitv(c, 370, top + 8, 430, t, hands=((-.35, 2.0), (1.75, .6)) if t < hit else ((-.8, .9), (1.6, 1.5)), mood='happy' if t < hit else 'shock', talk=.55 + .45 * math.sin(t * 17) if t < hit else 0, look=(0, 0) if t < hit else (1.4, 1.2), tilt_=ro if t < hit else 0); (torch(c, 604, top - 262, 150, .5 + .3 * math.sin(t * 17), 1, 0) if t < a else None)
        boat_and_bird(c, t, 370, yw, 740, 900, 600, over=him, lit=1.0, halo=0, ref=.5, look=(.2, .5 + .8 * v))
        if a <= t < hit + .04: torch(c, lerp(604, 716, v), lerp(738, yw + 10, v) - 150 * math.sin(math.pi * v), 150, .5 + 5 * v, 1, 0)
        splash(c, 716, yw + 14, t - hit, .75, 6, dur=.9)
        if t < hit: [text(c, 'HA', 370 + q * 260, 520 - 60 * w_, 92, SUN, stroke=13) for q, w_ in ((-1, (t * 1.7) % 1), (1, (t * 1.7 + .5) % 1))]
    vignette(c, .36)

# ---------------- down ----------------
def feet_(t):
    """How deep the flashlight is."""
    return lerp(2, 60, ramp(t, laugh.at(8), laugh.at(10) - .4)) if t < laugh.at(10) - .4 else lerp(60, 640, ramp(t, laugh.at(10) - .4, laugh.at(12) - .4) ** 1.2) if t < laugh.at(12) - .4 else lerp(640, 1960, ramp(t, laugh.at(12) - .4, laugh.t1 + .4) ** 1.1)
def s_sink1(c, t, u, d):
    """Two feet. Four. Ten."""
    yl = 560; k = u / d; y = lerp(yl + 40, 1130, ease(k * .92) ** .9)
    with Cam(c, 1.0 + .05 * k, 540, 900):
        c.save(); c.translate(0, yl - 800); dawn_bg(c, t, 800, 250, 720); c.restore(); under_(c, t, yl, 'dawn', 1.0); plankton(c, t, 50, 20, .6, box_=(-40, yl + 30, W + 40, H)); hull(c, 170, yl, 760, t, 1.0, sub=.55)
        lx = 742; [(line(c, [(lx + q * 22.5, yl - 6), (lx + q * 21, H + 40)], w, col)) for q in (-1, 1) for w, col in ((30, INK), (14.5, rgb('C79A5B')))]; heron(c, lx + 27.5, yl, 1000, 0, -1, 1.0); surf = [(-40 + 50 * i, yl + 5 * math.sin(i + t * 3)) for i in range(25)]; line(c, surf, 14, INK, .5); line(c, surf, 8, (1, 1, 1), .9); rings(c, lx, yl, t, 120, 2, .7, 1.8, .16, rgb('FFFBEA'))
        fish(c, lerp(1130, 930, ease(k * 1.2)), 900 + 10 * math.sin(t * 3), 150, t, -1, look=-.4); fish(c, lerp(1220, 980, ease(k * 1.1)), 1040 + 10 * math.sin(t * 3 + 1), 110, t + 1, -1); bubbles(c, 560, y - 40, t, 14, tall=max(40, y - yl - 40), size=17, spread=50, seed=5, speed=.9); torch(c, 560 + 20 * math.sin(t * 3), y, 190, math.pi / 2 + .30 * math.sin(t * 3.1), 1, 900, .22)
    vignette(c, .45)
def s_sink2(c, t, u, d):
    """The legs do not stop."""
    k = u / d; under_(c, t, -1500 - 900 * k, 'dawn', 0); wash(c, (.03, .03, .16), .35 + .45 * k); plankton(c, t, 70, 900, .75, streak=70); an = math.pi / 2 + .45 * math.sin(t * 2.6); jy = lerp(1500, 330, ease(k)); lx = 742 - 40 * k
    for q in (-1, 1):
        for w, col in ((30, INK), (15, nt('C79A5B', .85))): line(c, [(lx + q * 24, -60), (lx + q * 24, min(H + 60, jy - 220)), (lx + q * 8, jy)], w, col)
    P = [(lx + 26 * math.sin(i * .35 + t) * min(1, i / 6), jy - 20 + i * 70) for i in range(27)]; stalk(c, P, (34, 74), .85); c.arc(lx, jy - 10, 32, 0, 2 * math.pi); fill_stroke(c, nt('A9785A', .85), 11)
    y = 800 + 16 * math.sin(t * 2); soft(c, 440, y + 120, 520, 620, rgb('FFF3C0'), .16); torch(c, 440, y, 230, an, 1, 1100, .24); bubbles(c, 440, y - 90, t, 16, tall=760, size=22, spread=60, seed=7, speed=1.1); vignette(c, .6)
def s_sink3(c, t, u, d):
    """White things come up on both sides."""
    a = laugh.at(13); gone = t - (laugh.t1 + .20); k = ease(ramp(u, .05, laugh.t1 + .20 - (t - u))); under_(c, t, -2400, 'black', 0); plankton(c, t, 60, 1100 * (1 - .5 * k), .7, streak=90 * (1 - .6 * k)); y = 760; lit = 1 if gone < 0 else max(0, 1 - gone / .07)
    soft(c, 540, y + 160, 760, 820, rgb('FFF0B8'), .20 * lit); torch(c, 540, y, 240, math.pi / 2 + .7 * math.sin(t * 2.2), lit, 1300, .26); R = random.Random(7)
    for q in (-1, 1):
        for i in range(5):
            h = 2300; w = R.uniform(150, 200); x = 540 + q * (250 + 118 * i + R.uniform(-16, 16)); yy = lerp(H + 260 + 210 * i, 330 + 130 * i, k); near = clamp(1.05 - i * .20); c.new_path(); c.move_to(x - w, yy + h); c.curve_to(x - w * .8, yy + h * .5, x - w * .35 - q * 26, yy + h * .15, x - q * 46, yy); c.curve_to(x + w * .35 - q * 10, yy + h * .15, x + w * .85, yy + h * .5, x + w, yy + h); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(rgb('0B0820'), rgb('FFF6D8'), (.10 + .85 * near * (.6 + .4 * math.cos(1.4 * math.sin(t * 2.2) - q * .5))) * lit), 16)
    wash(c, (.01, .0, .03), 1 - lit) if lit < 1 else None; vignette(c, .7)
def s_head(c, t, u, d):
    """It looks at you."""
    k = ease(ramp(t, end.at(3), end.at(4) + .1))
    with Cam(c, 1.0 + .16 * ease(u / d), 560, 760):
        dawn_bg(c, t, 1100, 200, 980, a=.07); w = [(900, 1980), (1010, 1500), (900, 1150), (690, 860)]; line(c, _bz(w), 190, INK); line(c, _bz(w), 160, rgb(HL)); [line(c, [(870 + 22 * i, 1080 + 70 * i), (888 + 22 * i, 1120 + 70 * i)], 16, INK, .8) for i in range(6)]; heron_head(c, 620, 740, 190, -1, (lerp(.6, 0, k), lerp(.3, 0, k)), tilt=.02, eye=.35 + .5 * k, pupil=lerp(.42, .22, k), blink=1 if .30 < u < .40 else 0)
    vignette(c, .42)
def _bz(P, n=14): return [((1 - u) ** 3 * P[0][0] + 3 * (1 - u) ** 2 * u * P[1][0] + 3 * (1 - u) * u * u * P[2][0] + u ** 3 * P[3][0], (1 - u) ** 3 * P[0][1] + 3 * (1 - u) ** 2 * u * P[1][1] + 3 * (1 - u) * u * u * P[2][1] + u ** 3 * P[3][1]) for u in [i / n for i in range(n + 1)]]
def s_end(c, t, u, d):
    """That is not a bird."""
    sn = TOTAL - .30; m = lerp(.10, .62, ease(ramp(t, end.t1 - .15, end.t1 + 1.1))) + .30 * ease(ramp(t, end.t1 + 1.1, sn)); m *= 1 - ease(ramp(t, sn, sn + .13)); yl = 452; k = ease(ramp(u, 0, 1.1)); lk = ease(ramp(t, end.t1 + .75, end.t1 + 1.0)); shut = t > sn + .10
    with Cam(c, lerp(1.9, 1.0, k), lerp(330, 540, k), lerp(430, 900, k), 0, lerp(260, 0, k) + shake(t, sn + .12, 26)):
        c.save(); c.translate(0, yl - 800); dawn_bg(c, t, 800, 860, 730); c.restore(); under_(c, t, yl, 'dawn', .7, 620); lgrad(c, 0, yl + 60, 0, H, ((0, '060620', 0), (.35, '060620', .72), (1, '030312', .96))); c.rectangle(-300, yl + 60, W + 600, H); c.fill(); plankton(c, t, 60, 14, .6, box_=(-40, yl + 40, W + 40, H))
        monster(c, 540, 1010, 610, t, m, knob=True, look=(lerp(-.5, 0, lk), lerp(-1.1, .1, lk)), inner=.75 * (1 - ramp(t, sn, sn + .1)), blink=1 if end.t1 + .60 < t < end.t1 + .74 else 0)
        P = _bz([(330, yl + 6), (300, 610), (520, 560), (540, 742)], 26); stalk(c, P, (11, 58), 1.0, 1.0); hull(c, 560, yl, 250, t, 1.0, sub=.5); sitv(c, 560, yl - HULL_TOP * 250 + 4, 122, t, mood='shock', look=(-1.3, .6)); ship(c, 960, yl + 2, 150, t, 0, .95); line(c, [(-40 + 50 * i, yl + 3 * math.sin(i + t * 3)) for i in range(25)], 6, (1, 1, 1), .9); heron(c, 330, yl + 4, 196, t, 1, 1.0, look=(0, 0)); soft(c, 330, yl - 110, 190, 190, rgb('FFF6C8'), .55 + .20 * math.sin(t * 5))
    if shut: c.set_source_rgb(.01, .01, .04); c.paint()
    vignette(c, .36)

SHOTS = [(0, s_flip), (hook.at(6) - .06, s_miles), (hook.at(9) - .10, s_bird), (calm.t0 - .08, s_calm), (calm.at(6) - .06, s_shrug), (lost.t0 - .08, s_radio), (lost.at(6) - .06, s_phone), (title.t0 - .06, s_title), (top_.t0 - .08, s_water), (top_.at(5) - .06, s_ontop), (top_.at(8) - .06, s_heat),
         (shore.t0 - .08, s_shore), (shore.at(12) - .06, s_far), (shore.at(17) - .06, s_spot), (flar.t0 - .08, s_one), (flar.at(9) - .06, s_look), (night.t0 - .10, s_mid), (night.at(1) - .06, s_oneam), (night.at(3) - .06, s_twoam), (night.at(5) - .08, s_trails),
         (ship_.t0 - .08, s_engine), (ship_.at(6) - .08, s_light), (ship_.t1 + .22, s_red), (sun.t0 - .08, s_sunup), (sun.at(8) - .06, s_still), (wait.t0 - .08, s_wait), (wait.at(1) + .26, s_feet), (wait.at(2) - .06, s_two), (laugh.t0 - .08, s_laugh), (laugh.at(8) - .06, s_sink1), (laugh.at(10) - .40, s_sink2), (laugh.at(12) - .42, s_sink3), (end.t0 - .08, s_head), (end.at(5) - .06, s_end)]
STARTS = [a for a, _ in SHOTS] + [TOTAL]

def draw(c, t):
    c.set_source_rgb(*rgb('060825')); c.paint(); SUNNY[0] = ease(ramp(t, sun.at(1), sun.at(4) + .2))
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore()
    if f in (s_sink1, s_sink2, s_sink3): depth_hud(c, feet_(t), t)
    elif f not in (s_title, s_end): night_clock(c, minute(t), M0, M1, 1.0, math.exp(-((t - sun.t0 - .2) * 2.2) ** 2) * 1.4)
    elif f is s_end: night_clock(c, minute(t), M0, M1, 1 - ease(ramp(t, end.t1 - .1, end.t1 + .25)))
    draw_caption(c, CH, t, CAP_Y, hide=('title',))
    if sun.t0 - .08 <= t < sun.t0 + .06: wash(c, (1, .97, .86), .55 * (1 - (t - sun.t0 + .08) / .14))

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/ep10_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
