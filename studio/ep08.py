"""Episode 8: wolves around the cabin. No choice cards. A pattern the viewer can crack before he does: every time his face shows, they howl. His head is the moon."""
import sys
from assets_wolf import *
from assets_camp import bubble

PLAN = [('hook', 0, .16), ('look', .10, 1.35), ('title', .06, .34), ('relax', .10, .20), ('moon', .10, 1.15), ('duck', .12, 1.02), ('pee', .12, .20), ('hold', .08, .30), ('rules', .12, .14), ('tall', .10, .70), ('safe', .10, 1.45), ('live', .08, .46), ('four', .16, .44), ('sun', .16, .40), ('none', .10, .34), ('end', .10, 1.95)]
L, TOTAL = timeline('ep08', PLAN)
CH = caption_chunks(L)
hook, look, title, relax, moon_, duck, pee, hold, rules, tall, safe, live, four, sun, none, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and ch['t0'] > hook.at(7) - .10 or ch['key'] == 'rules' and rules.at(1) - .1 < ch['t0'] < rules.at(8) - .1: ch['col'] = EMBER
M0, M1 = 1346, 1858      # 10:26 PM to sunrise at 6:58
minute = clock([(0, 1346), (title.t0, 1347), (relax.t0, 1348), (duck.t0, 1351), (pee.t0, 1354), (pee.at(3) - .34, 1357), (pee.at(3) + .10, 1560), (hold.t0, 1561), (rules.t0, 1563), (tall.t0, 1565), (safe.t0, 1570), (live.t0, 1573), (four.t0 - .34, 1579), (four.t0 + .04, 1680), (four.t1, 1684), (sun.t0 - .36, 1690), (sun.t0 + .04, 1858), (TOTAL, 1861)])
def dim(c, a, col=(.03, .02, .09)): wash(c, col, a)
def cross(c, x, y, s, k):
    if k > 0: q = max(.02, out_back(k / .2, 2)); [line(c, [(x - s * q, y - s * q * m), (x + s * q, y + s * q * m)], w * s, col) for w, col in ((.50, INK), (.28, rgb('F0283C'))) for m in (1, -1)]
def redflash(c, u):
    if 0 < u < .16: wash(c, (1, .2, .2), .28 * (1 - u / .16))

# ---------------- the front of the cabin: used for the first shot, every howl, and the last shot ----------------
CXB, CYB, CSB = 540, 1066, 770
PACK = ((92, 1092, 236, 1, 'grey', 1.0), (988, 1096, 236, -1, 'sand', 1.0), (236, 1180, 300, 1, 'dark', 1.0), (858, 1186, 300, -1, 'brown', 1.0), (430, 1262, 318, 1, 'grey', 1.0), (676, 1272, 200, -1, 'white', 1.35))
def rise(u, i, d=.16): return ease(ramp(u, .03 * ((i * 5) % 6), .03 * ((i * 5) % 6) + d))
def front(c, t, k, up=0.0, howl=None, mood='scared', gaze=(0, .9), warm=0.0, curtain_=0.0, eyes=.9, him=True, tilt=0.0, pack=PACK, snowy=0.0, shade=None, sil=False, look_=None, spark=None, blink=0, asmoon=0.0):
    """k: how much of his light falls out; up: how far his face has risen (0 below the sill, 1 full); howl(i): each wolf."""
    scene8(c, k)
    def face(c, x, y, r):
        yy = y + r * (2.05 - 1.98 * up)
        if up > .02: moonface(c, x, yy, r * .80, k, mood=mood, look=gaze, tilt=tilt, spark=spark, blink=blink); plain_moon(c, x, yy, r * .80, asmoon)
    def shadow(c, x, y, r): c.save(); c.translate(x, y + r * .22); c.scale(r, r); c.new_path(); c.arc(0, .04, .50, 0, math.pi); c.line_to(-.54, -.10); c.curve_to(-.52, -.74, .52, -.74, .53, -.16); c.line_to(.95, -.06); c.curve_to(.98, .04, .80, .06, .50, .06); c.close_path(); fillc(c, (.20, .06, .07), .90); c.new_path(); c.move_to(-.8, 1.2); c.curve_to(-.8, .62, -.4, .56, 0, .56); c.curve_to(.4, .56, .8, .62, .8, 1.2); c.close_path(); fillc(c, (.20, .06, .07), .90); c.restore()
    W_ = aframe(c, CXB, CYB, CSB, t, k, him=shadow if sil else (face if him else None), warm=warm, curtain_=curtain_)
    if sil: c.save(); c.arc(*W_, 0, 2 * math.pi); c.clip(); wash(c, (1, .62, .20), .10); c.restore(); glow(c, W_[0], W_[1], W_[2] * 4.6, SUN, .40); lgrad(c, 0, CYB, 0, CYB + 420, ((0, 'FFB347', .20), (1, 'FFB347', 0))); poly(c, [(W_[0] - 150, CYB), (W_[0] + 150, CYB), (W_[0] + 420, CYB + 420), (W_[0] - 420, CYB + 420)]); c.fill()
    beams(c, *W_, k, t)
    for i, (x, y, s, f, co, big) in enumerate(pack):
        h = howl(i) if howl else 0; cast(c, x, y, s, W_[0], k); wolf_sit(c, x, y, s, t, h, f, co, (.30 if sil else .18) + (.64 if sil else .76) * k, eyes * (1 - .75 * k) * (1 - h), big=big, seed=i, snowy=snowy, up=max(h, .30 * k), ear=0, look=.6 if look_ is None else look_)
    return W_
def howls(c, u, dur, a=1.0):      # the letters of a full choir
    awoo(c, 96, 900, 74, u, dur, 5, -.62, rgb('FFFFFF'), a=a); awoo(c, 905, 838, 70, u - .10, dur - .10, 5, .62, rgb('CFE0FF'), flip=-1, a=a); awoo(c, 300, 520, 52, u - .24, dur - .24, 4, -.40, rgb('AFC6FF'), a=a)

# ---------------- hook ----------------
def s_first(c, t, u, d):
    """A round warm window, and eyes all around it."""
    k = ease(u / d)
    with Cam(c, 1.02 + .10 * k, 540, 760):
        front(c, t, 0.0, him=False, warm=1.0, sil=True, eyes=1.0, pack=PACK[:2] + PACK[4:], look_=.2)
        for x0, v, y, s, f, co in ((-150, 190, 1192, 330, 1, 'dark'), (1230, -170, 1204, 330, -1, 'brown')): wolf_trot(c, x0 + v * (u + .9), y, s, t * 7 + x0, f, co, .32, .95, big=1.0)
    vignette(c, .42)
def s_sill(c, t, u, d):
    """Right under the window. Do not."""
    it = ease(ramp(u, .30, d)); r = 168; x, y = 500, 1052
    with Cam(c, 1.05 + .06 * u / d, CX, 860, 3 * noise(t * 5)):
        loft(c, t, .85, .0); lamp8(c, 946, 800, 118, t); g = (.55 * math.sin(t * 3.1), -1.3)
        bust(c, x, y, r, t, hands=((-.98, 2.9), (lerp(1.05, .72, it), lerp(2.6, -.95, it))), bends=(1, -1 if it < .5 else -1), mood='scared', look=g, spark=.8, shiver=.5)
    vignette(c, .55)
def s_eyes(c, t, u, d):
    """Two, four, six, eight."""
    c.set_source_rgb(.018, .018, .075); c.paint(); lgrad(c, 0, 1150, 0, H, ((0, '1C1F58', 0), (1, '1C1F58', .9))); c.paint(); R = random.Random(12); P = [(540, 760, 1.5), (210, 640, 1.05), (868, 610, 1.0), (330, 1010, 1.2), (790, 980, 1.25), (560, 480, .62), (110, 860, .72), (985, 830, .75), (420, 420, .46), (720, 400, .42)]
    with Cam(c, 1.0 + .10 * u / d, CX, 760):
        for i, (x, y, s) in enumerate(P):
            a = ease(ramp(u, .06 + .10 * i, .20 + .10 * i)); bl = 1 if 1.0 + .07 * i < u < 1.09 + .07 * i else 0
            if a > .02: c.push_group(); wolf_face(c, x, y, 118 * s, look=(0, .1), coat=('grey', 'dark', 'brown', 'grey', 'dark')[i % 5], lit=.02, eyes=1.0, blink=bl, big=.95, smile=-.2); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
    vignette(c, .6)
def s_peek(c, t, u, d):
    """One eye, one crack in the curtain."""
    op = ease(ramp(u, .02, .42)); w = lerp(20, 300, op)
    with Cam(c, 1.0 + .10 * u / d, 540, 760):
        c.set_source_rgb(.02, .02, .08); c.paint(); glow(c, 540, 780, 760, rgb('CFE0FF'), .45 * op); c.save(); c.rectangle(540 - w, -60, 2 * w, H + 120); c.clip(); moonface(c, 560, 860, 460, .8, mood='shock', look=(0, .2 + .5 * op), halo=False); c.restore()
        for sd in (-1, 1):
            x = 540 + sd * w; c.new_path(); c.move_to(x, -60); c.curve_to(x + sd * 30, 500, x - sd * 40 * op, 900, x + sd * 26, H + 60); c.line_to(540 + sd * 900, H + 60); c.line_to(540 + sd * 900, -60); c.close_path(); fill_stroke(c, rgb('D9973A'), 24)
            for j in (1, 2, 3): xx = x + sd * (60 + 120 * j); c.new_path(); c.move_to(xx, -60); c.curve_to(xx + sd * 26, 600, xx - sd * 22, 1200, xx + sd * 10, H + 60); c.set_source_rgba(*INK, .40); c.set_line_width(15); c.stroke()
        m = 540 + w + 26; c.save(); c.translate(m, 1130); c.rotate(-.35); c.save(); c.scale(.9, 1); c.arc(0, 0, 118, 0, 2 * math.pi); c.restore(); fill_stroke(c, EMBER, 22); rr(c, -92, 96, 184, 74, 34); fill_stroke(c, PAPER, 20); rr(c, -106, 150, 212, 900, 50); fill_stroke(c, TEAL, 22); c.restore()
    vignette(c, .5)
def s_howl1(c, t, u, d):
    """He is there. They all go off at once."""
    k = ease(ramp(u, 0, .10));
    with Cam(c, 1.20 - .16 * out_cubic(u / .8), 540, 720, shake(t, look.t1, 20), shake(t, look.t1, 14, 7, 40)):
        front(c, t, k, 1.0, lambda i: rise(u, i), 'shock', (0, 1.0)); howls(c, u - .06, d + .2)
    wash(c, (.85, .92, 1), .5 * (1 - u / .10)) if u < .10 else None; vignette(c, .32)
def s_title(c, t, u, d):
    """From above: one roof, one ring."""
    aerial8(c, t, 1.0 - .13 * ease(u / d), -.05 + .12 * u / d); lgrad(c, 0, 0, 0, 1000, ((0, '10123E', .80), (.6, '10123E', .55), (1, '10123E', 0))); c.rectangle(0, 0, W, 1000); c.fill()
    with Cam(c, .97, CX, 640): title_words(c, u, 640)
    vignette(c, .55)

# ---------------- calm down ----------------
def s_breathe(c, t, u, d):
    """Curtain shut. In. Out."""
    out_ = u > relax.at(1) - relax.t0 - .02; b = math.sin(ramp(u, .06, .50) * math.pi / 2) * (1 - ease(ramp(u, .56, 1.2)))
    with Cam(c, 1.10 + .05 * u / d, CX, 860):
        loft(c, t, 1.0, .0); lamp8(c, 936, 800, 118, t); bust(c, 520, 1010 - 22 * b, 196, t, hands=((-.55, 2.35 - .3 * b), (.55, 2.35 - .3 * b)), mood='calm', blink=1 if u > .16 else 0, look=(0, 0), talk=.5 if out_ and u < 1.25 else 0)
        if out_: [puff(c, 600 + 330 * v, 1110 - 60 * v * v, 18 + 70 * v, (1, .95, .90), .62 * (1 - v)) for i in range(6) for v in (clamp((u - .50) / .95 - i * .08),) if v > 0]
    vignette(c, .45)
def heart8(c, x, y, s, col=rgb('F0283C'), rot=0.0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.new_path(); c.move_to(0, .42); c.curve_to(-.62, -.02, -.44, -.54, 0, -.22); c.curve_to(.44, -.54, .62, -.02, 0, .42); c.close_path(); fill_stroke(c, col, .10); c.restore()
def s_menu(c, t, u, d):
    """What a wolf wants for dinner."""
    b = u > relax.at(5) - relax.at(2) - .10; q1, q2 = out_back(u / .24, 1.6), out_back((u - (relax.at(5) - relax.at(2) - .10)) / .22, 1.8); no = .10 * math.sin(t * 15) * (b and u < d - .1)
    with Cam(c, 1.0 + .05 * u / d, CX, 860):
        scene8(c, .55); dim(c, .12); wolf_face(c, 540, 1000, 270, look=(-.9, -1.0) if not b else (.9, -1.0), coat='grey', lit=.95, tilt=no, spark=1 if not b else 0, smile=1 if not b else -.5, tongue=.9 if not b else 0, brow=0 if not b else -.8, blink=1 if b and u % .5 < .06 else 0)
        with Cam(c, max(.02, q1), 470, 820): bubble(c, 300, 500, 400, 300, (420, 760), r=130, think=True); elk(c, 270, 520, 150); heart8(c, 420, 430, 78 * (1 + .10 * math.sin(t * 12)))
        if b:
            with Cam(c, max(.02, q2), 650, 820): bubble(c, 800, 500, 380, 300, (665, 760), r=130, think=True); head(c, 780, 515, 78, mood='scared', halo=False); c.save(); c.translate(800, 610); c.rotate(-.12); rr(c, -92, -46, 184, 88, 22); fill_stroke(c, EMBER, 13); text(c, 'NAH', 0, 26, 72, PAPER); c.restore()
    vignette(c, .45)
def s_myth(c, t, u, d):
    """The picture everybody has seen."""
    a = relax.at(17) - .03; z = 1.0 + .07 * u / d
    with Cam(c, z, CX, 780, shake(t, a, 16), shake(t, a, 11, 7, 40)):
        g = cairo.RadialGradient(540, 700, 80, 540, 800, 1200); g.add_color_stop_rgb(0, *rgb('8F4A3C')); g.add_color_stop_rgb(1, *rgb('38192F')); c.set_source(g); c.paint(); [line(c, [(CX + i * 92, -60), (CX + i * 92, H + 60)], 7, INK, .35) for i in range(-8, 9)]
        glow(c, 540, 300, 620, rgb('FFC277'), .45); c.save(); c.translate(540, 250); c.rotate(.02 * math.sin(t * 2.2)); c.translate(-540, -250); painting(c, 540, 740, 660, 820, t); rubber(c, 'MYTH', 540, 965, 176, t - a); c.restore()
        head(c, 250 - 10 * u, 1780, 200, face=False, halo=False, tilt=-.10);
    vignette(c, .45)
def s_nomoon(c, t, u, d):
    """The place where it should be."""
    k = ease(u / d); q = out_back(ramp(u, .10, .42), 1.4)
    with Cam(c, 1.06, CX, 700, 0, lerp(-60, 40, k)):
        blit(c, clearing('dark'), -160, -30); c.save(); c.translate(560, 640); c.rotate(t * .12); [(c.new_path(), c.arc(0, 0, 214, i * math.pi / 10, i * math.pi / 10 + .17), c.set_source_rgba(.86, .90, 1, .75), c.set_line_width(9), c.stroke()) for i in range(20)]; c.restore()
        sw = .07 * math.sin(t * 3.4) + .5 * (1 - q); c.save(); c.translate(560, 380); c.rotate(sw); [line(c, [(0, 0), (sd * 150, 180)], 8, rgb('E8C9A0')) for sd in (-1, 1)]; c.arc(0, 0, 16, 0, 2 * math.pi); fill_stroke(c, SUN_L, 7); plank_box(c, -212, 172, 424, 208, 26, rgb('A8694A'), 17); text(c, 'OUT TONIGHT', 0, 268, 70, PAPER, stroke=8); text(c, '- THE MOON', 40, 340, 50, SUN_L, stroke=6); c.restore()
    vignette(c, .45)
def s_rise(c, t, u, d):
    """Something round and bright comes up."""
    up = ease(ramp(u, .02, .55)); k = ease(ramp(u, .12, .62)); h0 = .48
    with Cam(c, 1.16 + .06 * u / d, 540, 700, shake(t, STARTS[SHOT_I['s_rise']] + h0, 8)):
        front(c, t, k, up, lambda i: rise(u - h0, i, .18), 'calm', (.9 * math.sin(t * 2.2), .7)); howls(c, u - h0 - .04, d - h0 + .2)
    vignette(c, .36)

# ---------------- duck, peek, duck ----------------
def loft_him(c, t, up, lamp=.45, open_=.9, **face):
    """Inside, from the middle of the room: up 0 = flat under the sill, 1 = his whole face in the window."""
    loft(c, t, lamp, open_, k=up); y = lerp(1100, 690, up); glow(c, 540, y, 430, rgb('CFE0FF'), .30 * up)
    hy = (980 + 30 * (1 - up) - y) / 178; bust(c, 540, y, 178, t, hands=((-1.34, hy), (1.34, hy)), bends=(-1, 1) if up > .3 else (1, -1), front=(True, True), **face)
def s_drop(c, t, u, d):
    k = ease(ramp(t, duck.at(1) - .06, duck.at(1) + .14)); b = max(0, 1 - abs(t - duck.at(1) - .18) / .10) * 18
    with Cam(c, 1.03 + .04 * u / d, CX, 860, shake(t, duck.at(1) + .12, 9)): loft_him(c, t, 1 - k, mood='shock' if k < .6 else 'scared', look=(0, -.2) if k < .5 else (.1, -1.2), shiver=.6 * k); [line(c, [(540 + sd * (240 + 20 * i), 760 + 70 * i), (540 + sd * (240 + 20 * i), 900 + 70 * i)], 13, PAPER, math.sin(math.pi * clamp((t - duck.at(1)) / .3))) for sd in (-1, 1) for i in (0, 1)] if 0 < t - duck.at(1) < .3 else None
    vignette(c, .5)
def s_quiet(c, t, u, d):
    """Dark, and not a sound. They look at each other."""
    with Cam(c, 1.10 + .03 * u / d, 540, 840): front(c, t, 0.0, him=False, howl=lambda i: .9 * (1 - ease(ramp(u, 0, .14))), eyes=1.0, look_=math.sin(t * 5))
    vignette(c, .42)
def s_up(c, t, u, d):
    k = ease(ramp(u, .05, .40))
    with Cam(c, 1.05 + .05 * u / d, CX, 820): loft_him(c, t, .66 * k, mood='scared', look=(.8 * math.sin(t * 7), -.4), spark=.8)
    vignette(c, .5)
def s_howl2(c, t, u, d):
    with Cam(c, 1.26 - .10 * out_cubic(u / .7), 540, 760, shake(t, STARTS[SHOT_I['s_howl2']], 18), shake(t, STARTS[SHOT_I['s_howl2']], 12, 7, 41)): front(c, t, ease(ramp(u, 0, .08)), 1.0, lambda i: rise(u, i, .12), 'shock', (0, 1.0)); howls(c, u - .02, d + .6)
    wash(c, (.85, .92, 1), .45 * (1 - u / .09)) if u < .09 else None; vignette(c, .32)
def s_letters(c, t, u, d):
    """He ducks, and the howl falls out of the air."""
    a = ramp(t, duck.at(6) - .05, duck.at(6) + .06); v = t - duck.at(6)
    with Cam(c, 1.16, 540, 760):
        front(c, t, 1 - a, 1 - ease(ramp(t, duck.at(6) - .08, duck.at(6) + .06)), lambda i: 1 - ease(ramp(v, .02 * i, .10 + .02 * i)), 'shock', (0, 1), eyes=1.0)
        if v < 0: howls(c, 1.0, 3.0)
        else: awoo_fall(c, 96, 900, 74, v, 5, -.62, ground=1190); awoo_fall(c, 905, 838, 70, v, 5, .62, rgb('CFE0FF'), 1200, -1, 5); awoo_fall(c, 300, 520, 52, v, 4, -.40, rgb('AFC6FF'), 1090, 1, 9)
    vignette(c, .40)
def s_small(c, t, u, d):
    """Then the smallest one, a little late."""
    a = duck.at(7) - STARTS[SHOT_I['s_small']] + .56; h = ease(ramp(u, a, a + .10)) * (1 - ease(ramp(u, a + .52, a + .64))); side = ease(ramp(u, a + .30, a + .44)); bl = 1 if .30 < u < .38 else 0
    with Cam(c, 1.0 + .05 * u / d, 540, 1000):
        scene8(c, .10, y=-190); [wolf_front(c, x, y, s, t, co, .42, seed=i, look=(sd * 1.0 * side, .7 * side), blink=bl, ear=.15 * side, brow=-.4 * side, tilt=sd * .05 * side, eyes=.35) for i, (x, y, s, co, sd) in enumerate(((150, 1190, 640, 'dark', 1), (930, 1190, 640, 'brown', -1), (330, 1260, 660, 'grey', 1), (760, 1260, 660, 'sand', -1)))]
        wolf_front(c, 545, 1350, 430, t, 'white', .72, big=1.3, eyes=.2, mouth=.55 * h, blink=1 if h > .4 else 0, tilt=.10 * h, look=(0, 0) if u < a + .6 else (.9 * math.sin(t * 9), .3), brow=1 if u > a + .5 else 0, wide=.6 if u > a + .5 else 0, smile=-.2)
        awoo(c, 612, 880, 84, u - a, .84, 1, -.22, SUN_L, word='AROO?')
    vignette(c, .45)

# ---------------- two o'clock ----------------
def s_curtain(c, t, u, d):
    """There. Shut."""
    a = pee.at(1) - pee.t0; k = ease(ramp(u, a, a + .20)); pat = t > pee.at(2) + .1
    with Cam(c, 1.02 + .05 * u / d, CX, 860, shake(t, pee.at(1) + .20, 9)):
        loft(c, t, 1.0, 1 - k); lamp8(c, 960, 800, 118, t); hx = lerp(1.55, .34, k); cl = .22 * abs(math.sin(t * 13)) if pat else 0
        bust(c, 540, 1050, 172, t, hands=((-hx - cl, -1.35 if not pat else 1.9), (hx + cl, -1.35 if not pat else 1.9)), bends=(-1, 1) if not pat else (1, -1), front=(pat, pat), mood='smug', look=(0, -1.0) if not pat else (0, 0))
    vignette(c, .45)
def s_bed(c, t, u, d):
    """Drip. Drip. Drip."""
    P_ = .46; v = (u % P_) / P_; dr = pee.at(9) - pee.at(3); wide = u > .66; sq = ease(ramp(t, pee.at(6) - .1, pee.at(9)))
    with Cam(c, 1.03 + .07 * u / d, 480, 900, 3 * noise(t * 9) * sq):
        loft(c, t, .10, .0); lamp8(c, 960, 700, 118, t, .10); wash(c, (.06, .10, .40), .20); rr(c, -90, 760, 220, 640, 40); fill_stroke(c, rgb('5E2F33'), 22); rr(c, 60, 940, 420, 190, 80); fill_stroke(c, rgb('C9CFEE'), 20)
        head(c, 300, 920 - 4 * math.sin(t * 2), 150, mood='tired' if not wide else ('shock' if sq < .4 else 'cold'), blink=0 if wide else 1, look=(1.4, -.2) if wide else (0, 0), tilt=-.12, talk=0); quilt8(c, 100, 1050, 860, 700, .62); [(c.arc(x, 1066, 46, 0, 2 * math.pi), fill_stroke(c, mix(EMBER, INK, .25), 17)) for x in (190, 420)]
        if wide: kn = 60 * sq; c.new_path(); c.move_to(560, 1072); c.curve_to(590, 1072 - 150 - kn + 14 * math.sin(t * 26) * sq, 740, 1072 - 150 - kn - 14 * math.sin(t * 26) * sq, 800, 1072); c.close_path(); fill_stroke(c, mix((.05, .03, .12), rgb('D9503F'), .62), 16)
        c.new_path(); c.move_to(820, 300); c.line_to(900, 300); c.line_to(862, 640); c.close_path(); fill_stroke(c, rgb('CFE6FF'), 12); line(c, [(846, 320), (858, 520)], 8, (1, 1, 1), .8)      # icicle through the roof
        if v < .8: y = lerp(650, 1000, (v / .8) ** 2); oval(c, 862, y, 13, 19); fill_stroke(c, rgb('8FD0FF'), 7)
        else: [oval(c, 862 + dx * (v - .8) * 5, 985 - 60 * math.sin((v - .8) * 5 * math.pi), 8, 9) or fill_stroke(c, rgb('8FD0FF'), 5) for dx in (-60, 0, 60)]
        rr(c, 786, 1000, 152, 130, 18); fill_stroke(c, rgb('9AA3C8'), 15); line(c, [(780, 1000), (944, 1000)], 22, INK); line(c, [(784, 1000), (940, 1000)], 8, rgb('C9D0EE'))
    vignette(c, .55)
def pairs(c, t, P, k=1.0):
    for i, (x, y, s) in enumerate(P):
        bl = (t * .7 + i * .37) % 1 < .05
        for sd in (-1, 1):
            if not bl: glow(c, x + sd * s * .5, y, s * 1.1, AMBER, .75 * k); oval(c, x + sd * s * .5, y, s * .26, s * .20, sd * .3); fillc(c, 'FFE993', k); oval(c, x + sd * s * .5, y, s * .07, s * .13); fillc(c, INK, k)
def s_far(c, t, u, d):
    """A long path, a very small house, a lot of eyes."""
    k = ease(u / d)
    with Cam(c, 1.0 + .16 * k, 560, 930):
        scene8(c, .10, y=-90); c.new_path(); c.move_to(552, 1000); c.curve_to(500, 1090, 640, 1180, 470, 1420); c.curve_to(380, 1600, 330, 1800, 300, 2000); c.line_to(840, 2000); c.curve_to(800, 1780, 760, 1580, 720, 1420); c.curve_to(740, 1200, 590, 1100, 574, 1000); c.close_path(); fillc(c, '6B74C4', .55)
        glow(c, 563, 930, 260, rgb('8FA6FF'), .30); outhouse(c, 563, 1004, 172, t, .35)
        P = [(410, 1008, 26), (700, 1002, 26), (330, 1080, 38), (806, 1070, 38), (214, 1190, 58), (906, 1176, 56), (90, 1370, 84), (1000, 1340, 82)]
        for i, (x, y, s) in enumerate(P): wolf_sit(c, x, y + s * 2.0, s * 3.6, t, 0, 1 if x < 560 else -1, ('grey', 'dark', 'brown')[i % 3], .10, 1.0, seed=i, look=.4)
        sw = .03 * math.sin(t * 2); c.save(); c.translate(250, 940); c.rotate(-.06 + sw); line(c, [(0, -30), (0, 420)], 40, INK); line(c, [(0, -30), (0, 420)], 20, mix(WOODY, INK, .2)); poly(c, [(-190, -120), (150, -120), (214, -52), (150, 16), (-190, 16)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(rgb('B98A5E'), INK, .12), 17); text(c, 'BATHROOM', -14, -28, 64, PAPER, stroke=8); c.restore()
    vignette(c, .52)
def full(c, x, y, s, t, k=1.0, roll=True, tail=0.0, rollhand=1, **kw):
    """Him on his feet, lighting up the snow around him, a roll of paper in one mitten."""
    glow(c, x, y - s * .80, s * 1.15, rgb('CFE0FF'), .42 * k); soft(c, x, y, s * .62, s * .10, (.92, .95, 1), .55 * k); soft(c, x, y + 4, s * .20, s * .035, (0, 0, .08), .6); hands = kw.get('hands', ((-.15, .19), (.15, .19))); o = hero(c, x, y, s, **kw)
    if roll: h = hands[rollhand]; paper_roll(c, o['shoulder'][0] + h[0] * s, o['shoulder'][1] + h[1] * s - s * .03, s * .12, .3, tail, t)
    return o
def s_dance(c, t, u, d):
    """Hold it."""
    p = t * 13; hop = 22 * abs(math.sin(p)); q = out_back((t - hold.at(3) + .05) / .24, 1.7)
    with Cam(c, 1.04 + .05 * u / d, CX, 900):
        loft(c, t, 1.0, .0); c.rectangle(-60, -60, W + 120, H + 120); fillc(c, (.10, .04, .08), .35); lamp8(c, 930, 560, 118, t); hero(c, 520 + 16 * math.sin(p), 1240 - hop, 720, feet=((.05 + .03 * math.sin(p), -.02), (-.05 - .03 * math.sin(p), 0)), hands=((-.05, .27), (.06, .27)), crouch=.28 + .10 * math.sin(p), lean=.05 * math.sin(p), mood='cold', look=(.3, -.6), pack=False)
        [(oval(c, 520 + sd * (200 + 40 * v), 560 + 160 * v * v + 30 * i, 11, 17, sd * .4), fill_stroke(c, rgb('8FD0FF'), 6)) for sd in (-1, 1) for i in (0, 1) for v in ((t * 1.7 + i * .5) % 1,)]
        if t > hold.at(3) - .05:
            with Cam(c, max(.02, q), 640, 620, rot=.03): bubble(c, 790, 440, 420, 270, (650, 600), r=130, think=True); c.save(); c.translate(790, 440); line(c, [(-120, -40), (-6, -40), (14, -20), (14, 6)], 66, INK); line(c, [(-120, -40), (-6, -40), (14, -20), (14, 6)], 38, rgb('AEB6D6')); line(c, [(-52, -44), (-52, -86)], 30, INK); line(c, [(-88, -90), (-16, -90)], 38, INK); line(c, [(-88, -90), (-16, -90)], 18, EMBER); line(c, [(14, 32), (14, 100)], 40, INK); line(c, [(14, 32), (14, 100)], 24, rgb('5FB4FF')); [line(c, [(8 + 8 * j, 30 + ((t * 260 + 30 * j) % 60)), (8 + 8 * j, 48 + ((t * 260 + 30 * j) % 60))], 5, (1, 1, 1)) for j in (0, 1)]; [(oval(c, 14 + dx * (.6 + .4 * math.sin(t * 20 + dx)), 104 - 12 * abs(math.sin(t * 14 + dx)), 11, 8), fill_stroke(c, rgb('8FD0FF'), 6)) for dx in (-52, -26, 26, 52)]; c.restore()
    vignette(c, .48)
def s_burst(c, t, u, d):
    """He cannot."""
    k = out_back(ramp(u, .02, .20), 1.5)
    with Cam(c, 1.62 - .10 * u / d, 540, 940, shake(t, STARTS[SHOT_I['s_burst']] + .04, 16)):
        scene8(c, .55 * clamp(k)); aframe(c, CXB, CYB, CSB, t, .15, warm=.35, door=clamp(k), curtain_=1.0); glow(c, 540, 960, 420, rgb('CFE0FF'), .5 * clamp(k))
        full(c, 540, 1082 + 26 * ease(ramp(u, .1, .5)), 330 * (.94 + .06 * k), t, clamp(k), mood='shock', look=(0, 0), hands=((-.17, -.02), (.19, -.05)), rollhand=1, pack=False)
        for i, (x, y, s, f, co) in enumerate(((190, 1150, 250, 1, 'dark'), (890, 1160, 250, -1, 'brown'), (330, 1215, 230, 1, 'grey'), (770, 1224, 160, -1, 'white'))): wolf_sit(c, x, y, s, t, 0, f, co, .16 + .5 * clamp(k), .5, up=.12, seed=i, big=1.35 if co == 'white' else 1)
    vignette(c, .42)

# ---------------- how to walk past a wolf ----------------
def ghost(c, x, y, s, a, t, **kw):
    c.push_group(); sticker(c, (x - s, y - s * 1.35, x + s, y + 50), lambda c: hero(c, x, y, s, **kw), rim=(1, 1, 1), w=8, a=1); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def s_norun(c, t, u, d):
    a = rules.at(2) - STARTS[SHOT_I['s_norun']]; v = ease(ramp(u, .25, a + .1)); ph = t * 15; gx = lerp(520, 250, v)
    with Cam(c, 1.02 + .04 * u / d, CX, 900, shake(t, rules.at(2), 12)):
        scene8(c, .85); [wolf_sit(c, x, y, s, t, 0, -1, co, .92, 0, up=.18, seed=i) for i, (x, y, s, co) in enumerate(((960, 1100, 260, 'sand'), (860, 1190, 330, 'dark')))]
        full(c, 560, 1210, 560, t, 1, mood='scared', look=(1.2, .1), hands=((-.14, .17), (.17, .08)), facing=1)
        if v > .02: ghost(c, gx, 1210, 540, .80 * min(1, v * 3), t, facing=-1, lean=-.28, feet=((.20 * math.cos(ph), -.10 * max(0, math.sin(ph))), (-.20 * math.cos(ph), -.10 * max(0, -math.sin(ph)))), hands=((-.18, .02), (.16, .10)), mood='shock', look=(-1, 0), pack=False)
        cross(c, 250, 940, 150, u - a)
    redflash(c, u - a); vignette(c, .42)
def s_noback(c, t, u, d):
    a = rules.at(7) - STARTS[SHOT_I['s_noback']]; k = ease(ramp(u, .1, a)); x, y = 540, 1190
    with Cam(c, 1.02 + .06 * u / d, CX, 860, shake(t, rules.at(7), 12)):
        scene8(c, .85); [wolf_front(c, xx + sd * -60 * k, yy, s * (1 + .10 * k), t, co, .92, look=(sd * .6, .2), smile=1 if k > .5 else 0, seed=i, ear=0, spark=.6 * k, big=bg) for i, (xx, yy, s, co, sd, bg) in enumerate(((180, 1130, 430, 'dark', -1, 1), (900, 1130, 430, 'sand', 1, 1)))]
        glow(c, x, 760, 640, rgb('CFE0FF'), .40); r = 176; hd = 760; c.new_path(); c.move_to(x - 236, 1960); c.curve_to(x - 250, 1150, x - 190, 990, x, 960); c.curve_to(x + 190, 990, x + 250, 1150, x + 236, 1960); c.close_path(); fill_stroke(c, TEAL, 22); rr(c, x - 150, 1040, 300, 380, 60); fill_stroke(c, SUN, 20); rr(c, x - 108, 1230, 216, 130, 28); fill_stroke(c, mix(SUN, INK, .15), 15); head(c, x, hd, r, face=False); cross(c, x, 900, 190, u - a)
    redflash(c, u - a); vignette(c, .42)
def s_chase(c, t, u, d):
    """What happens then."""
    z = t * 900; vgrad(c, [(0, '16205A'), (.45, '30488E'), (.52, '5470B4')], 0, 1900); R = random.Random(3)
    for i in range(22): tree8(c, (i * 97 - z * .22) % 1500 - 200, 1010, 220 + 70 * (i % 3), rgb('26397A'), None, i)
    for i in range(11): tree8(c, (i * 210 - z * .55) % 1900 - 300, 1070, 420 + 90 * (i % 3), rgb('182557'), (.79, .87, 1), 50 + i)
    c.rectangle(-20, 1040, W + 40, H); lgrad(c, 0, 1040, 0, H, ((0, 'C9DDFF', 1), (1, '5D7DC6', 1))); c.fill(); [line(c, [((i * 260 - z) % 1900 - 400, 1090 + (i * 71) % 420), ((i * 260 - z) % 1900 - 220, 1090 + (i * 71) % 420)], 12, (1, 1, 1), .6) for i in range(9)]
    ph = t * 16; hx = 820 + 14 * math.sin(t * 5); full(c, hx, 1200, 470, t, .9, tail=1.3, rollhand=0, lean=.30, feet=((.21 * math.cos(ph), -.11 * max(0, math.sin(ph))), (-.21 * math.cos(ph), -.11 * max(0, -math.sin(ph)))), hands=((-.24, -.10 + .05 * math.sin(ph)), (.20, .02 - .05 * math.sin(ph))), mood='shock', look=(-1.2, 0), pack=False)
    for i, (x, y, s, co, bg) in enumerate(((180, 1150, 330, 'dark', 1), (70, 1250, 360, 'grey', 1), (400, 1262, 220, 'white', 1.35))): wolf_trot(c, x + 24 * math.sin(t * 3 + i * 2), y, s, t * 13 + i, 1, co, .95, 0, .19, .8, .12, big=bg)
    [puff(c, x - 230 * v, 1210 - 50 * v + 20 * i, 14 + 34 * v, (1, 1, 1), .7 * (1 - v)) for i in range(5) for x in (700, 330) for v in ((t * 2.4 + i / 5) % 1,)]; vignette(c, .35)
def s_tall(c, t, u, d):
    """Tall. Arms. Small talk."""
    a, b, q_ = tall.at(1) - tall.t0 + .08, tall.at(2) - tall.t0 + .08, tall.at(4) - .06; g = out_back(ramp(u, a - .06, a + .16), 1.4); ar = out_back(ramp(u, b - .04, b + .18), 1.4); s = lerp(540, 640, g); q = out_back((t - q_) / .24, 1.6); tk = .15 + .8 * abs(math.sin(t * 10)) if t > q_ else 0; w = .03 * math.sin(t * 5)
    with Cam(c, 1.0 + .05 * u / d, CX, 900):
        scene8(c, .9); full(c, 540, 1230, s, t, 1, tail=.35 * clamp(ar), rollhand=1, crouch=lerp(.40, 0, g), hands=((lerp(-.15, -.25, ar) - w, lerp(.19, -.33, ar)), (lerp(.15, .25, ar) + w, lerp(.19, -.33, ar))), feet=((-.12, 0), (.12, 0)), mood='smug' if t < q_ else 'happy', look=(0, 0), talk=tk, pack=False)
        for i, (x, y, sz, f, co, bg) in enumerate(((96, 1170, 330, 1, 'dark', 1), (985, 1176, 330, -1, 'brown', 1), (240, 1290, 300, 1, 'grey', 1), (850, 1300, 210, -1, 'white', 1.35))): wolf_sit(c, x, y, sz, t, 0, f, co, .92, 0, up=.42 + .10 * math.sin(t * 2 + i), tilt=(.22 * math.sin(t * 3 + i) if t > q_ else 0), seed=i, big=bg)
        if t > q_:
            with Cam(c, max(.02, q), 600, 620, rot=.02): bubble(c, 540, 402, 760, 168, (610, 580)); text(c, 'COME HERE OFTEN?', 540, 432, 84, INK)
    vignette(c, .40)
def s_back(c, t, u, d):
    """Backwards, slowly, all the way."""
    v = u / d; x = lerp(690, 350, ease(v)); p = t * 6.5; st = lambda q: (.10 * math.cos(q), -.05 * max(0, math.sin(q))); h0 = tall.t1 - STARTS[SHOT_I['s_back']]; hw = lambda i: (.35 + .65 * ease(ramp(u, h0 - .05 + .05 * i, h0 + .20 + .05 * i))) * ease(ramp(u, .4, 1.2))
    with Cam(c, 1.02 + .03 * v, 480, 900):
        scene8(c, .95); o = outhouse(c, 118, 1140, 560, t, .25); full(c, x, 1190, 520, t, 1, tail=.8, rollhand=1, facing=1, lean=-.06, hands=((-.22, -.32 + .02 * math.sin(t * 9)), (.24, -.34)), feet=(st(-p), st(-p + math.pi)), mood='scared', look=(1.3, .1), pack=False)
        for i, (xx, y, s, co, bg) in enumerate(((900, 1130, 270, 'sand', 1), (1010, 1216, 340, 'dark', 1), (820, 1290, 350, 'grey', 1), (560, 1330, 200, 'white', 1.35))): wolf_sit(c, xx, y, s, t, 0, -1, co, .95, 0, up=hw(i), mouth=.75 * ease(ramp(u, h0, h0 + .2)), blink=1 if u > h0 else 0, seed=i, big=bg)
        awoo(c, 1010, 900, 60, u - h0 - .02, .9, 4, .30, rgb('E8F0FF'), flip=-1)
    vignette(c, .42)

# ---------------- the outhouse ----------------
def s_safe(c, t, u, d):
    """Bolt. Breath. Then he sees the hole in the door."""
    a = safe.at(5) - STARTS[SHOT_I['s_safe']] - .1; k = ease(ramp(u, a, a + .5)); bolt = ease(ramp(u, .10, .20)); z = lerp(1.02, 1.34, ease(ramp(u, a - .1, d + .1)))
    with Cam(c, z, 540, 640, shake(t, STARTS[SHOT_I['s_safe']] + .04, 18)):
        inside_out(c, t, .46, lambda c: blit(c, clearing('dark'), -160, -400)); glow(c, 460, 1120, 620, rgb('CFE0FF'), .32); rr(c, lerp(700, 800, bolt), 948, 170, 20, 8); fill_stroke(c, SUN, 9); x, y, r = 430, 1130, 176; bust(c, x, y, r, t, hands=((-1.0, 2.6), (.9, 2.3)), mood='happy' if u < .55 else ('calm' if u < a else 'smug'), look=(0, 0) if u < a else (1.0, -1.4), tilt=.10 * k); paper_roll(c, x + .9 * r, y + 2.15 * r, 96, .2, 0, t)
        if u < .5: [line(c, [(540 + math.cos(q) * 330, 860 + math.sin(q) * 420), (540 + math.cos(q) * (330 + 90 * out_cubic(u * 4)), 860 + math.sin(q) * (420 + 80 * out_cubic(u * 4)))], 15, PAPER, max(0, 1 - u * 2.4)) for q in (-2.6, -2.1, -1.0, -.5)]
        if u > a: [line(c, [(540 + math.cos(q) * 210, 590 + math.sin(q) * 210), (540 + math.cos(q) * 262, 590 + math.sin(q) * 262)], 13, SUN_L, .5 + .5 * math.sin(t * 10)) for q in [i * math.pi / 4 for i in range(8)]]
    vignette(c, .52)
def s_look(c, t, u, d):
    """His face goes up to the hole."""
    k = ease(ramp(u, .02, .55)); y = lerp(1130, 640, k)
    with Cam(c, 1.30 + .12 * u / d, 540, 640):
        inside_out(c, t, .40, lambda c: blit(c, clearing('lit'), -160, -400)); glow(c, 540, y, 520, rgb('CFE0FF'), .30); x = lerp(430, 540, k); r = 186; c.new_path(); c.move_to(x - 230, 2100); c.curve_to(x - 240, y + 420, x - 190, y + 250, x, y + 210); c.curve_to(x + 190, y + 250, x + 240, y + 420, x + 230, 2100); c.close_path(); fill_stroke(c, TEAL, 22); head(c, x, y, r, face=False)
    vignette(c, .52)
def s_howl3(c, t, u, d):
    """From outside: a small moon in a small door, and what it does."""
    k = ease(ramp(u, 0, .10)); T0 = STARTS[SHOT_I['s_howl3']]
    with Cam(c, 2.15 - 1.09 * out_cubic(max(0, u - .10) / .55), 540, 690, shake(t, T0, 14), shake(t, T0, 10, 7, 40)):
        scene8(c, k); h = outhouse(c, 540, 1130, 860, t, k, him=lambda c, x, y, r: moonface(c, x + r * .30, y - r * .06, r * 1.42, k, mood='shock', look=(-.9, .2))); beams(c, h[0] - h[2] * .4, h[1], h[2], k, t, spread=.9)
        for i, (x, y, s, f, co, bg) in enumerate(((110, 1130, 270, 1, 'sand', 1), (975, 1130, 270, -1, 'grey', 1), (250, 1230, 330, 1, 'dark', 1), (845, 1236, 330, -1, 'brown', 1), (640, 1300, 200, -1, 'white', 1.35))): cast(c, x, y, s, 540, k); wolf_sit(c, x, y, s, t, rise(u, i, .13), f, co, .94, 0, seed=i, big=bg)
        howls(c, u - .03, d + .3)
    wash(c, (.85, .92, 1), .45 * (1 - u / .09)) if u < .09 else None; vignette(c, .34)
def s_live(c, t, u, d):
    """He has made himself at home."""
    with Cam(c, 1.0 + .05 * u / d, CX, 860):
        inside_out(c, t, .62, lambda c: blit(c, clearing('dark'), -160, -400), hx=540, hy=470, r=104); glow(c, 450, 1000, 700, rgb('FFC277'), .22); c.save(); c.translate(250, 720); c.rotate(-.05 + .02 * math.sin(t * 2)); rr(c, -112, -92, 224, 184, 14); fill_stroke(c, rgb('F0DFC4'), 16); text(c, 'HOME', 0, -22, 62, EMBER_D); text(c, 'SWEET', 0, 26, 40, TEAL); text(c, 'HOME', 0, 74, 46, EMBER_D); c.restore(); line(c, [(250, 610), (250, 640)], 6, INK)
        painting(c, 838, 700, 150, 190, t); x, y, r = 540, 960, 172; q = rgb('F3E4C8')
        bust(c, x, y, r, t, hands=((-.62, 2.2), (.75, 2.1)), mood='tired', look=(0, 0), blink=1 if .62 < u < .72 else 0)
        for i in range(4): yy = y + r * (1.02 + .16 * i); c.new_path(); c.move_to(x - r * (.86 + .05 * i), yy - 14); c.curve_to(x - r * .4, yy + 46, x + r * .4, yy + 46, x + r * (.86 + .05 * i), yy - 14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*INK); c.set_line_width(50); c.stroke_preserve(); c.set_source_rgb(*PAPER); c.set_line_width(32); c.stroke()
        paper_roll(c, x + r * .98, y + r * 1.32, 78, .7); mx, my = x + r * .72, y + r * 2.0; rr(c, mx - 62, my - 78, 124, 140, 20); fill_stroke(c, EMBER, 17); [puff(c, mx + 12 * math.sin(v * 7 + i), my - 90 - 170 * v, 10 + 30 * v, (1, 1, 1), .5 * (1 - v)) for i in range(4) for v in ((t * .5 + i / 4) % 1,)]; c.arc(mx - 14, my + 14, 44, 0, 2 * math.pi); fill_stroke(c, EMBER, 16)
        rr(c, 806, 1190, 140, 130, 22); fill_stroke(c, rgb('C9623C'), 17); [line(c, [(876, 1190), (876 + dx, 1190 - dy)], w, k_) for dx, dy in ((-90, 130), (-34, 190), (36, 186), (92, 124)) for w, k_ in ((34, INK), (18, rgb('4FA86A')))]
    vignette(c, .46)
SEATS = ((150, 1140, 250, 1, 'sand', 1), (930, 1140, 250, -1, 'grey', 1), (300, 1206, 290, 1, 'dark', 1), (782, 1212, 290, -1, 'brown', 1), (450, 1290, 300, 1, 'grey', 1), (650, 1300, 190, -1, 'white', 1.35))
def s_circle(c, t, u, d):
    """Four o'clock. Snow has settled on them. The stars have moved, they have not."""
    k = ease(u / d)
    with Cam(c, 1.04 + .07 * k, 540, 900):
        c.save(); scene8(c, .16); c.restore(); c.save(); c.rectangle(-100, -100, W + 200, 860); c.clip(); [(c.new_path(), c.arc(620, 900, 170 + (i * 83) % 860, (i * 2.4) % 6.28 + k * .5, (i * 2.4) % 6.28 + k * .5 + .10 + .16 * k), c.set_source_rgba(1, 1, 1, .55), c.set_line_width(3), c.stroke()) for i in range(60)]; c.restore()
        outhouse(c, 540, 1100, 660, t, .25); wash(c, (.05, .07, .30), .12); [wolf_sit(c, x, y, s, t * .5, 0, f, co, .40, .55, seed=i, big=bg, snowy=.55 + .55 * k, up=.10, blink=1 if (t * .9 + i * .31) % 1 < .07 else 0) for i, (x, y, s, f, co, bg) in enumerate(SEATS)]
    snow(c, t * .35, .12, .5, .45, (0, 1)); vignette(c, .46)
def s_stare(c, t, u, d):
    """The audience."""
    k = ease(u / d); o = four.at(11) - STARTS[SHOT_I['s_stare']]
    with Cam(c, 1.0 + .12 * k, 540, 960):
        scene8(c, .20, y=-250); F = ((60, 1040, 520, 'sand'), (380, 1010, 520, 'dark'), (700, 1012, 520, 'grey'), (1020, 1040, 520, 'brown'), (215, 1250, 640, 'grey'), (865, 1250, 640, 'sand'))
        for i, (x, y, s, co) in enumerate(F): bl = 1 if (t * .8 + i * .23) % 1 < .06 else 0; wolf_front(c, x, y, s, t, co, .46, snowy=.8, seed=i, eyes=.45, blink=bl, look=(0, -.3), tilt=.0 if i != 2 else .16 * ease(ramp(u, 1.6, 1.8)), smile=0)
        wolf_front(c, 540, 1330, 420, t, 'white', .70, snowy=1.1, big=1.3, eyes=.25, look=(0, -.5), spark=1, tongue=.8 * ease(ramp(u, 1.4, 1.6)), smile=.6)
    snow(c, t * .35, .12, .5, .45, (0, 1)); vignette(c, .48)

# ---------------- sunrise ----------------
def sunny(c, x, y, r, t, k=1.0): glow(c, x, y, r * 8, rgb('FFE9A8'), .85 * k); [(poly(c, [(x, y), (x + 1700 * math.cos(a), y + 1700 * math.sin(a)), (x + 1700 * math.cos(a + .15), y + 1700 * math.sin(a + .15))]), fillc(c, SUN_L, .10 * k)) for a in [i * math.pi / 9 + t * .05 for i in range(18)]]; c.arc(x, y, r, 0, 2 * math.pi); fillc(c, 'FFF9E2', k)
def dawn8(c, t, sy, k=1.0, x=300, dy=-150, night=0.0):
    blit(c, clearing('dawn'), -160, dy); c.save(); c.rectangle(-300, -300, W + 600, 1010 + dy + 318); c.clip(); sunny(c, x, sy, 92, t, k); c.restore(); blit(c, clearing('dawn', sky=False), -160, dy)
    if night > .01: wash(c, (.10, .08, .32), .62 * night)
def s_sunup(c, t, u, d):
    k = out_cubic(u / d * 1.05); n = 1 - ease(ramp(u, .0, .8))
    with Cam(c, 1.0 + .06 * k, 540, 900):
        dawn8(c, t, lerp(960, 640, k), ease(ramp(u, .02, .7)), night=n); outhouse(c, 640, 1100, 640, t, 0, dawn=lerp(.3, 1, 1 - n)); [wolf_sit(c, x + (0 if x < 540 else 40), y, s, t, 0, f, co, lerp(.5, 1, 1 - n), 0, seed=i, big=bg, snowy=1.0, up=.08) for i, (x, y, s, f, co, bg) in enumerate(SEATS)]
    vignette(c, .28)
def s_face(c, t, u, d):
    """The door opens, one last howl, then the light climbs up his face."""
    T0 = STARTS[SHOT_I['s_face']]; a = sun.at(9) - T0 - .10; op = ease(ramp(u, .0, .26)); g = SUNNY[0]; v = t - (T0 + a + .30); hw = ease(ramp(u, .18, .34)) * (1 - ease(ramp(v, 0, .10)))
    with Cam(c, 1.04 + .10 * u / d, 560, 820):
        dawn8(c, t, 640, 1, x=190); 
        def room(c): c.set_source_rgb(*rgb('2B1530')); c.paint()
        outhouse(c, 590, 1120, 900, t, 0, dawn=.7 + .3 * g, open_=op, inside=room); hx, hy = 604, 700; c.save(); c.rectangle(470, 200, 700, 906); c.clip(); glow(c, hx, hy, 420, mix(rgb('CFE0FF'), SUN_L, g), .6); hero(c, hx, 1104, 520, mood='tired' if g < .5 else 'happy', look=(-1.2, .2), hands=((-.15, .19), (.17, .02)), pack=False, halo=False); c.restore()
        ly = lerp(1500, 60, ease(ramp(u, a - .40, a + .42))); lgrad(c, 0, ly - 170, 0, ly + 170, ((0, (.12, .08, .34), .46), (1, (.12, .08, .34), 0))); c.paint(); lgrad(c, 0, ly - 40, 0, ly + 330, ((0, 'FFE29A', 0), (.3, 'FFE29A', .30 * (1 - g) + .05), (1, 'FFE29A', 0))); c.paint()
        for i, (x, y, s, f, co, bg) in enumerate(((110, 1130, 270, 1, 'sand', 1), (262, 1226, 330, 1, 'dark', 1), (930, 1236, 330, -1, 'brown', 1), (760, 1310, 200, -1, 'white', 1.35))): wolf_sit(c, x, y, s, t, hw, f, co, 1, 0, seed=i, big=bg, tilt=.20 * ease(ramp(v, .25, .45)) * (1 if i % 2 else -1), blink=1 if hw > .4 or .55 < v < .62 else 0)
        if v < 0: awoo(c, 70, 830, 74, u - .22, 9, 5, -.45, PAPER); awoo(c, 1010, 900, 64, u - .30, 9, 4, .5, SUN_L, flip=-1)
        else: awoo_fall(c, 70, 830, 74, v, 5, -.45, ground=1160); awoo_fall(c, 1010, 900, 64, v, 4, .5, SUN_L, 1200, -1, 4)
    vignette(c, .28)
def s_yawn(c, t, u, d):
    y_ = lambda i: math.sin(math.pi * clamp((u - .04 - .10 * i) / .62)) ** .7 if .04 + .10 * i < u < .66 + .10 * i else 0
    with Cam(c, 1.0 + .06 * u / d, 540, 960):
        dawn8(c, t, 560, 1, x=540, dy=-260); [wolf_front(c, x, y, s, t, co, 1, snowy=.5, seed=i, yawn=y_(i), tilt=(-.10, .10, .04)[i] * y_(i), big=bg) for i, (x, y, s, co, bg) in enumerate(((210, 1240, 640, 'grey', 1), (870, 1240, 640, 'brown', 1), (540, 1330, 460, 'white', 1.3)))]
    vignette(c, .28)
def s_home(c, t, u, d):
    """Off to bed, all of them. The small one looks back."""
    k = u / d
    with Cam(c, 1.0 + .04 * k, 540, 900):
        dawn8(c, t, 600, 1, x=250); outhouse(c, 960, 1110, 560, t, 0, dawn=1); hero(c, 800, 1236, 400, mood='shock' if u < .5 else 'calm', look=(-1.2, .1), facing=-1, hands=((-.16, .17), (.15, .16)), pack=False)
        for i, (x, y, s, co, bg) in enumerate(((30, 1085, 190, 'dark', 1), (170, 1105, 215, 'sand', 1), (330, 1130, 245, 'brown', 1), (510, 1160, 270, 'grey', 1), (640, 1206, 185, 'white', 1.35))): v = x - 190 * u; wolf_trot(c, v, y, s, t * 9 + i * 1.7, -1, co, 1, 0, .15, .6, 0, look_back=1 if co == 'white' and u > .35 else 0, big=bg)
    vignette(c, .28)

# ---------------- the trail camera ----------------
def photo(c, i, t, up=1.0, k=1.0, live=0.0, howl_=1.0, film=1.0):
    """What the camera on the tree saw. The photos hold still."""
    sg = SUNNY[0]; SUNNY[0] = 0.0; tt = t if live else 3.3 + i
    if i == 0: front(c, tt, k, up, lambda j: howl_, 'calm', (0, .7), asmoon=film)
    elif i == 1: scene8(c, .95); outhouse(c, 118, 1140, 560, tt, .2); o = full(c, 420, 1190, 520, tt, 1, tail=.8, facing=1, lean=-.06, hands=((-.22, -.32), (.24, -.34)), feet=((.10, 0), (-.08, -.03)), mood='scared', look=(1.3, .1), pack=False); plain_moon(c, *o['head'], o['r'], film); [wolf_sit(c, xx, y, s, tt, 1, -1, co, .95, 0, seed=j, big=bg) for j, (xx, y, s, co, bg) in enumerate(((900, 1130, 270, 'sand', 1), (1010, 1216, 340, 'dark', 1), (820, 1290, 350, 'grey', 1), (600, 1330, 200, 'white', 1.35)))]
    else: scene8(c, 1); h = outhouse(c, 540, 1130, 860, tt, 1, him=lambda c, x, y, r: plain_moon(c, x, y, r * 1.5, 1)); beams(c, h[0] - h[2] * .4, h[1], h[2], 1, tt, spread=.9); [wolf_sit(c, x, y, s, tt, 1, f, co, .94, 0, seed=j, big=bg) for j, (x, y, s, f, co, bg) in enumerate(((110, 1130, 270, 1, 'sand', 1), (975, 1130, 270, -1, 'grey', 1), (250, 1230, 330, 1, 'dark', 1), (845, 1236, 330, -1, 'brown', 1)))]
    grey_film(c, film); SUNNY[0] = sg
INFO = (('10:26 PM', '14 F'), ('2:04 AM', '6 F'), ('2:11 AM', '6 F')); PV = ((540, 740), (540, 900), (540, 780))
def on_screen(i, t):
    def f(c, w, h): c.save(); q = w / 1080 * 1.12; c.translate(w / 2, h / 2 - 30); c.scale(q, q); c.translate(-PV[i][0], -PV[i][1]); photo(c, i, t); c.restore()
    return f
TCX, TCY, TCS = 540, 760, .98
def s_cam(c, t, u, d):
    """The camera on the tree has it all."""
    i = 0 if u < .52 else (1 if u < .98 else (2 if u < 1.44 else 0)); q = out_back(ramp(u, 0, .28), 1.3); j = max(0, 1 - ((u - .52) % .46) / .09) if u > .52 else 0
    with Cam(c, 1.0 + .03 * u / d, CX, 860):
        dawn8(c, t, 560, 1, x=880, dy=-60); poly(c, [(-80, -60), (190, -60), (150, H), (-140, H)]); fill_stroke(c, rgb('6A4038'), 24); [line(c, [(20 + (n * 53) % 120, n * 130), (14 + (n * 47) % 120, n * 130 + 90)], 11, INK, .4) for n in range(16)]
        yy = lerp(1500, TCY, q); trailcam(c, TCX, yy, TCS, on_screen(i, t), INFO[i], .0)
        for sd in (-1, 1): c.save(); c.translate(TCX + sd * 410, yy + 330 + (8 * j if sd > 0 else 0)); c.rotate(sd * .20); c.save(); c.scale(.8, 1); c.arc(0, 0, 122, 0, 2 * math.pi); c.restore(); fill_stroke(c, EMBER, 21); rr(c, -92, 98, 184, 76, 34); fill_stroke(c, PAPER, 19); rr(c, -108, 152, 216, 900, 52); fill_stroke(c, TEAL, 21); c.restore()
    wash(c, (1, 1, 1), .25 * j); vignette(c, .30)
def s_end(c, t, u, d):
    """Closer. It is not a photo any more. He sees it too, and shuts the curtain: the film can start again."""
    z = ease(ramp(u, .0, .62)); a = end.t1 - STARTS[SHOT_I['s_end']]; live = u > .62; cu = ease(ramp(u, a + 1.32, a + 1.52)); k = 1 - ease(ramp(u, a + 1.36, a + 1.50)); hw = clamp(1 - ease(ramp(u, a + 1.40, a + 1.50))); sg = SUNNY[0]
    if z < .999:
        q = TCS * 640 / 1080 * 1.12; sc = math.exp(lerp(math.log(q), math.log(1.02), z)); sx, sy = lerp(TCX, 540, z), lerp(TCY + TCS * (-390 + 320 - 30), 760, z); zz = sc / q
        with Cam(c, zz, TCX, TCY - TCS * 100, sx - TCX, sy - (TCY - TCS * 100)): dawn8(c, t, 560, 1, x=880, dy=-60); trailcam(c, TCX, TCY, TCS, on_screen(0, t), INFO[0])
        if z > .55: f = ease(ramp(z, .55, .95)); c.push_group(); c.save(); c.translate(540, 760); c.scale(1.02, 1.02); c.translate(-540, -740); photo(c, 0, t); c.restore(); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(f)
    else:
        SUNNY[0] = 0.0; sh = ease(ramp(u, a + .62, a + .80)); see = u > a + .70
        with Cam(c, 1.02 + .02 * ramp(u, .62, d), 540, 760, 0, 20 * (1 - ease(ramp(u, .62, 1.4)))):
            if cu < .98: am = 1 - ease(ramp(u, a + .02, a + .46)); front(c, t, k, 1.0, lambda i: hw, 'calm' if not see else 'shock', (0, .7) if not see else (0, 0), curtain_=cu, asmoon=am); grey_film(c, am); howls(c, u - .74, a + 1.42 - .74) if k > .5 else None
            else: front(c, t, 0.0, him=False, warm=1.0, sil=True, eyes=1.0, look_=.2)
        SUNNY[0] = sg
    vignette(c, .36)

SHOTS = [(0, s_first), (hook.at(7) - .06, s_sill), (look.t0 - .06, s_eyes), (look.at(4) - .08, s_peek), (look.t1 - .02, s_howl1), (title.t0 - .06, s_title), (relax.t0 - .06, s_breathe), (relax.at(2) - .06, s_menu), (relax.at(7) - .06, s_myth), (moon_.t0 - .06, s_nomoon), (moon_.at(5) - .12, s_rise),
         (duck.t0 - .06, s_drop), (duck.at(2) - .12, s_quiet), (duck.at(3) - .08, s_up), (duck.at(4) + .34, s_howl2), (duck.at(5) - .06, s_letters), (duck.at(7) - .10, s_small), (pee.t0 - .06, s_curtain), (pee.at(3) - .06, s_bed), (pee.at(10) - .06, s_far), (hold.t0 - .06, s_dance), (hold.at(6) - .06, s_burst),
         (rules.t0 - .08, s_norun), (rules.at(3) - .06, s_noback), (rules.at(8) - .08, s_chase), (tall.t0 - .08, s_tall), (tall.at(7) - .06, s_back), (safe.t0 - .08, s_safe), (safe.at(10) - .08, s_look), (safe.t1 + .02, s_howl3), (live.t0 - .06, s_live), (four.t0 - .08, s_circle), (four.at(8) - .08, s_stare),
         (sun.t0 - .08, s_sunup), (sun.at(5) - .06, s_face), (sun.at(14) - .08, s_yawn), (sun.at(16) - .02, s_home), (none.t0 - .08, s_cam), (end.t0 - .06, s_end)]
STARTS = [a for a, _ in SHOTS] + [TOTAL]; SHOT_I = {f.__name__: i for i, (_, f) in enumerate(SHOTS)}
GOLD_AT = sun.at(9) - .10

def draw(c, t):
    c.set_source_rgb(*rgb('0B0A22')); c.paint(); SUNNY[0] = ease(ramp(t, GOLD_AT, GOLD_AT + .34))
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i])
    if f is not s_title: night_clock(c, minute(t), M0, M1, 1.0 if f is not s_end else 1 - ease(ramp(t, end.t0 + .2, end.t0 + .7)), math.exp(-((t - sun.t0 - .2) * 2.2) ** 2) * 1.4)
    draw_caption(c, CH, t, hide=('title',))
    if sun.t0 - .08 <= t < sun.t0 + .08: wash(c, (1, .97, .86), .60 * (1 - (t - sun.t0 + .08) / .16))

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/ep08_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
