"""Episode 5: a bear stands outside the tent all night. What does it want? A list, crossed off one by one."""
import sys
from assets_camp import *

PLAN = [('hook', 0, .16), ('call', .05, .16), ('title', .08, .34), ('food', .08, .20), ('tooth', .06, .26), ('you', .08, .42), ('talk', .10, .26), ('stand', .12, .46), ('run', .10, .22), ('chat', .10, .42), ('cold', .16, .52), ('sun', .16, .62), ('cub', .08, .30), ('mom', .16, .72), ('end', .08, 1.35)]
L, TOTAL = timeline('ep05', PLAN)
CH = caption_chunks(L)
hook, call, title, food, tooth, you, talk, stand, run, chat, cold, sun, cub, mom, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and ch['t0'] > hook.at(7) - .10 or ch['key'] == 'run' and ch['words'][0][0] == "DON'T.": ch['col'] = EMBER
M0, M1 = 1420, 1788      # 11:40 PM to sunrise at 5:48
minute = clock([(0, 1420), (call.at(6), 1421), (call.at(9) + .2, 1427), (title.t0, 1428), (food.t0, 1430), (you.t0, 1436), (talk.t0, 1438), (stand.t0 - .34, 1446), (stand.t0 + .04, 1500), (run.t0, 1506), (chat.t0, 1512), (chat.t1, 1600), (cold.t0 - .34, 1606), (cold.t0 + .04, 1680), (sun.t0 - .36, 1690), (sun.t0 + .04, 1788),
                (cub.at(3) - .24, 1789), (cub.at(3) + .06, 1252), (cub.t1 + .10, 1254), (mom.t0 - .06, 1790), (TOTAL, 1791)])
SH = (.17, .06, .11)      # the colour of a shadow on the tent

# ---------------- inside ----------------
def tent_back(c, t, k=.6, lamp=0.0, dawn=0.0, frost_=0.0):
    """Inside the tent looking the other way, at him. k: how much light there is."""
    a = lambda v: mix(rgb('1A0E20'), mix(v, rgb('FFE2A0'), .30 * dawn + .16 * lamp), clamp(k + .30 * lamp)); g = cairo.RadialGradient(CX, 700, 80, CX, 800, 980); g.add_color_stop_rgb(0, *a(mix(TENT_L, TENT, .35))); g.add_color_stop_rgb(.55, *a(TENT)); g.add_color_stop_rgb(1, *a(TENT_D)); c.set_source(g); c.paint()
    for x in (-700, -330, 330, 700): c.new_path(); c.move_to(CX, -60); c.curve_to(CX + x * .5, 300, CX + x, 800, CX + x * 1.25, 1500); c.set_source_rgba(*INK, .32); c.set_line_width(9); c.stroke()
    for sd in (-1, 1): c.new_path(); c.move_to(CX, -90); c.curve_to(CX + sd * 340, 260, CX + sd * 560, 820, CX + sd * 610, 1500); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*mix(rgb('55608F'), rgb('C9D0EE'), clamp(k))); c.set_line_width(10); c.stroke()
    if frost_ > .02: frost(c, -60, -60, W + 120, H + 120, frost_)
def bagged(c, x, y, r, t=0, hands=None, bends=(1, -1), k=1.0, top=1.62, shiver=0.0, **face):
    """Him sitting up in the sleeping bag."""
    sx = shiver * r * .022 * math.sin(t * 58); x += sx; bust(c, x, y, r, t, hands=((-.5, 2.8), (.5, 2.8)), front=(False, False), **face); q = lambda v: mix(rgb('0E1026'), v, k)
    c.new_path(); c.move_to(x - r * 1.9, y + r * 9); c.curve_to(x - r * 1.95, y + r * 3.4, x - r * 1.62, y + r * (top + .5), x - r * 1.36, y + r * top); c.curve_to(x - r * .6, y + r * (top + .30), x + r * .6, y + r * (top + .30), x + r * 1.36, y + r * top); c.curve_to(x + r * 1.62, y + r * (top + .5), x + r * 1.95, y + r * 3.4, x + r * 1.9, y + r * 9); c.close_path(); fill_stroke(c, q(BAG), r * .115)
    for i in range(5): yy = y + r * (top + .95 + .72 * i); w_ = r * (1.62 + .06 * i); c.new_path(); c.move_to(x - w_, yy); c.curve_to(x - w_ * .4, yy + r * .24, x + w_ * .4, yy + r * .24, x + w_, yy); c.set_source_rgb(*q(BAG_D)); c.set_line_width(r * .07); c.stroke()
    c.new_path(); c.move_to(x - r * 1.40, y + r * (top - .06)); c.curve_to(x - r * .6, y + r * (top + .26), x + r * .6, y + r * (top + .26), x + r * 1.40, y + r * (top - .06)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*INK); c.set_line_width(r * .40); c.stroke_preserve(); c.set_source_rgb(*q(BAG_L)); c.set_line_width(r * .20); c.stroke()
    if hands: a = ((x - r * .82, y + r * 1.75), (x + r * .82, y + r * 1.75)); [sleeve(c, a[i], (x + h[0] * r, y + h[1] * r), r, bends[i]) for i, h in enumerate(hands) if h]
def dim(c, a, col=(.03, .02, .09)): wash(c, col, a)
def cross(c, x, y, s, k):
    if k > 0: q = max(.02, out_back(k / .2, 2)); [line(c, [(x - s * q, y - s * q * m), (x + s * q, y + s * q * m)], w * s, col) for w, col in ((.62, INK), (.36, rgb('F0283C'))) for m in (1, -1)]
def flies(c, t, n=16, seed=5, box_=(0, 620, W, 1500), a=1.0):
    R = random.Random(seed)
    for i in range(n): x = R.uniform(box_[0], box_[2]) + 60 * math.sin(t * R.uniform(.3, .8) + i); y = R.uniform(box_[1], box_[3]) + 34 * math.sin(t * R.uniform(.5, 1.1) + i * 2); b = max(0, math.sin(t * R.uniform(1.2, 2.4) + i * 1.7)) ** 2 * a; glow(c, x, y, 34, rgb('E8F56A'), .8 * b); c.arc(x, y, 4.5, 0, 2 * math.pi); fillc(c, 'F6FFB0', b)

# ---------------- shots: f(c, t, u, d) ----------------
def s_wall(c, t, u, d):
    """The shape on the tent wall."""
    k = ease(u / d); lean = .018 * math.sin(t * 1.1)
    with Cam(c, 1.0 + .16 * k, 540, 720, 3 * noise(t * 2)):
        tent_in(c, t, .95, lambda c: bear_stand(c, 548, 1330, 806 + 10 * math.sin(t * 1.9), t, flat=SH, lean=lean), sway=.5); bag_top(c, t, .55, breathe=t * 2.2)
    head(c, 540, 1800 - 24 * k, 215, face=False, halo=False, tilt=.02 * math.sin(t * 2)); vignette(c, .55)
def s_quiet(c, t, u, d):
    """He has a mitten over his own mouth."""
    k = t - hook.at(9) + .04
    with Cam(c, 1.03 + .07 * u / d, CX, 860, 4 * noise(t * 5)):
        tent_back(c, t, .38); dim(c, .20); glow(c, CX, 860, 760, rgb('FFB566'), .20); sx = .5 * 290 * .022 * math.sin(t * 58); bagged(c, CX, 880, 290, t, shiver=.5, mood='scared', look=(.15, -.1), spark=.9, k=.8); arm3(c, (CX + 270 + sx, 1375), (CX + 372 + sx, 1262), (CX + 66 + sx, 1052), 290)
        q = out_back((u - .06) / .24, 1.6)
        if q > .02:
            with Cam(c, max(.02, q), 800, 560, rot=.06): bubble(c, 800, 520, 300, 170, (700, 690)); text(c, 'SHH', 800, 560, 118, INK)
        if k > 0: q = max(.02, out_back(k / .2, 2)); [line(c, [(800 - 150 * q, 520 - 96 * q * m), (800 + 150 * q, 520 + 96 * q * m)], w, col) for w, col in ((50, INK), (27, rgb('F0283C'))) for m in (1, -1)]
    vignette(c, .6)
def outside(c, t, bear_=True, glow_=0.0, bx=816, by=1392, bs=790, tx=376, ty=1352, ts=640, tod='night', lit=.62, head_=None, inside=None, moon_=(850, 420, 74), sit=False, cheek=False, open_=0.0, fl=1.0):
    blit(c, camp(tod), -110, 0)
    if moon_ and tod != 'dawn': moon(c, *moon_)
    tent_out(c, tx, ty, ts, t, glow_, shade=.42 if tod == 'night' else .10, inside=inside, open_=open_)
    c.save(); c.translate(bx, by); c.scale(1, .16); glow(c, 0, 0, bs * .36, (0, 0, .04), .8); c.restore()
    if glow_ > .02 and bear_: glow(c, bx - 60, by - bs * .35, bs * .7, SUN, .20 * glow_)
    if bear_: (bear_sit if sit else bear_stand)(c, bx, by, bs, t, lit=lit, head_=head_ or {}, **(dict(cheek=cheek) if sit else {}))
    if fl > .01 and tod != 'dawn': flies(c, t, a=fl)
def s_night(c, t, u, d):
    with Cam(c, 1.0 + .10 * ease(u / d), 640, 1000): outside(c, t, bx=812, lit=.58, head_=dict(look=(-1.6, .6), eyes=.35, nose_=t, smile=0, brow=-.35))
    vignette(c, .5)
def s_stays(c, t, u, d):
    """The moon crosses the sky. The bear does not move."""
    v = ease(u / d); a = lerp(-2.5, -.62, v); c.save(); blit(c, camp('night'), -110, 0)
    for i in range(46): r = 300 + (i * 97) % 760; b = (i * 2.39) % 6.28; c.new_path(); c.arc(540, 1200, r, b + v * .5, b + v * .5 + .16 + .10 * (i % 3)); c.set_source_rgba(1, 1, 1, .34); c.set_line_width(3.2); c.stroke()
    c.restore(); moon(c, 540 + 560 * math.cos(a), 1130 + 760 * math.sin(a), 70)
    with Cam(c, 1.18, 700, 1180):
        c.save(); c.rectangle(-200, 1006, 1500, 1200); c.clip(); blit(c, camp('night'), -110, 0); c.restore(); tent_out(c, 390, 1352, 640, t, 0, shade=.42); c.save(); c.translate(812, 1392); c.scale(1, .16); glow(c, 0, 0, 290, (0, 0, .04), .8); c.restore(); bear_stand(c, 812, 1392, 790, t, lit=.58, head_=dict(look=(-1.6, .6), eyes=.35, smile=0, brow=-.35, blink=1 if .40 < u < .52 else 0))
    vignette(c, .5)

def ic_apple(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); [(c.arc(k * .17, .06, .29, 0, 2 * math.pi), fill_stroke(c, rgb('E8485A'), .09)) for k in (-1, 1)]; oval(c, 0, .08, .26, .26); fillc(c, rgb('E8485A')); line(c, [(0, -.18), (.06, -.42)], .08, INK); oval(c, .20, -.36, .16, .08, -.4); fill_stroke(c, rgb('5CB85C'), .06); oval(c, -.22, -.06, .07, .10, .4); fillc(c, (1, 1, 1), .7); c.restore()
def ic_paste(c, x, y, s): toothpaste(c, x + s * .12, y, s * .98, -.62)
def ic_me(c, x, y, s): head(c, x, y + s * .06, s * .40, mood='shock', halo=False, sun=0)
def ic_cub(c, x, y, s): bear_head(c, x, y, s * .46, cub=True, soft=1)
def pencil(c, x, y, s, rot=-.9):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); poly(c, [(0, 0), (.20, -.075), (.20, .075)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('F0D9B8'), .035); poly(c, [(0, 0), (.075, -.028), (.075, .028)]); fillc(c, rgb('F0283C')); rr(c, .20, -.078, .95, .156, .02); fill_stroke(c, rgb('F0283C'), .035); c.restore()
def page(c, t, rows, tk=1.0, z=1.0, tip=None, y=805):
    """The notebook on his sleeping bag, in lantern or moonlight. rows: (label, icon, appear, cross, ring)."""
    c.set_source_rgb(*mix(BAG_D, INK, .28)); c.paint(); [(c.new_path(), c.move_to(-20, 120 + i * 250), c.curve_to(300, 60 + i * 250, 780, 180 + i * 250, W + 20, 110 + i * 250), c.set_source_rgba(*INK, .35), c.set_line_width(16), c.stroke()) for i in range(8)]; glow(c, CX, y, 860, rgb('FFE7B0'), .34)
    with Cam(c, z, CX, y):
        notebook(c, t, CX, y, 800, rows, tk=tk)
        if tip: x_, y_ = tip; pencil(c, x_, y_, 420, -.72); mitt(c, x_ + 330, y_ - 170 + 420, .74, -.5)
    vignette(c, .5)
def mitt(c, x, y, s, rot=0.0, flip=1):
    c.save(); c.translate(x, y); c.scale(flip, 1); c.rotate(rot); c.scale(s, s); rr(c, -130, 180, 260, 1500, 60); fill_stroke(c, TEAL, 22); rr(c, -110, 118, 220, 92, 40); fill_stroke(c, PAPER, 20); c.save(); c.scale(.82, 1); c.arc(0, 0, 150, 0, 2 * math.pi); c.restore(); fill_stroke(c, EMBER, 22); c.save(); c.translate(-108, -30); c.rotate(-.55); rr(c, -42, -92, 84, 150, 42); c.restore(); fill_stroke(c, EMBER, 20); c.restore()
ROW = (('FOOD', ic_apple), ('TOOTHPASTE', ic_paste), ('ME?!', ic_me)); NW, NY = 800, 805
def rowy(i, n=3): return NY - NW * 1.28 / 2 + NW * (.565 + (.245 if n < 4 else .188) * i)
def s_list(c, t, u, d):
    a = lambda i: ramp(u, .34 + .13 * i, .56 + .13 * i); page(c, t, [(lab, ic, a(i), 0, 0) for i, (lab, ic) in enumerate(ROW)], z=punch(u, .10) + .03 * u / d)
def crossing(i, t0):
    def f(c, t, u, d):
        k = ease(ramp(u, .08, .36)); x = lerp(CX - NW * .30, CX + NW * .22, k); y = rowy(i) + 6; page(c, t, [(lab, ic, 1, 1 if j < i else (k if j == i else 0), 0) for j, (lab, ic) in enumerate(ROW)], z=1.0 + .04 * u / d, tip=(x, y) if u < .50 else (x + 60 * (u - .5) * 4, y - 40))
    f.__name__ = f's_cross{i + 1}'; return f
s_cross1, s_cross2 = crossing(0, food), crossing(1, tooth)
def s_ring(c, t, u, d):
    """So that leaves you."""
    k = ease(ramp(t, you.at(3) - .10, you.at(3) + .24)); z = 1.0 + .26 * ease(ramp(t, you.at(3) - .05, you.t1 + .4))
    with Cam(c, z, CX, rowy(2) - 40, 5 * noise(t * 9) * k): page(c, t, [(lab, ic, 1, 1 if j < 2 else 0, k if j == 2 else 0) for j, (lab, ic) in enumerate(ROW)])
    vignette(c, .3)

def s_title(c, t, u, d):
    """Something rises behind his tent."""
    k = out_back(ramp(u, .22, .75), 1.2)
    with Cam(c, 1.0 + .04 * u / d, CX, 1200):
        blit(c, camp('night'), -110, 0); wash(c, (.04, .02, .12), .30); glow(c, CX, 1420, 800, SUN, .34); y = lerp(1500, 1235, k)
        c.save(); c.rectangle(-60, 0, W + 120, 1440); c.clip(); bear_head(c, 560, y, 178, lit=.40, eyes=.9, smile=0, brow=-.3, look=(0, .8), blink=1 if 1.15 < u < 1.25 else 0); c.restore()
        tent_out(c, 520, 1700, 760, t, .85, shade=.2, open_=.62); head(c, 526, 1602, 74, mood='scared', look=(.2, -1.4), halo=False)
    with Cam(c, .97, CX, 740): title_words(c, u, 740)
    flies(c, t, 14, 8); vignette(c, .5)

# ---- food, toothpaste ----
def woodbg(c, t, z=1.0, x=CX): 
    with Cam(c, z, CX, 1300): blit(c, camp('night'), -110, 0)
def clang(t, t0): return math.exp(-(t - t0) * 9) * math.cos((t - t0) * 46) if t >= t0 else 0.0
def s_box(c, t, u, d, brush=False, t_shut=None, ask=None):
    t_shut = t_shut or food.at(8) - .06; k = ease(ramp(t, t_shut - .26, t_shut)); r = clang(t, t_shut)
    with Cam(c, 1.0 + .06 * u / d, CX, 900, 10 * r, 5 * r):
        blit(c, camp('night'), -110, 60 - 60); wash(c, (.03, .02, .12), .18); c.save(); c.translate(CX, 1210); c.scale(1, .13); glow(c, 0, 0, 620, (0, 0, .03), .9); c.restore(); glow(c, CX, 820, 800, SUN, .26); foodbox(c, CX, 1210, 900, 1 - k, True, brush, t)
        if t > t_shut: [line(c, [(CX + math.cos(a) * 500, 850 + math.sin(a) * 370), (CX + math.cos(a) * (500 + 90 * out_cubic((t - t_shut) * 5)), 850 + math.sin(a) * (370 + 70 * out_cubic((t - t_shut) * 5)))], 17, PAPER, max(0, 1 - (t - t_shut) * 2.6)) for a in (-2.7, -2.2, -1.57, -.95, -.45)]
        if ask is not None and t < t_shut - .20: q = out_back((t - ask) / .22, 1.8); text(c, '?', CX + 10, 700, 330 * max(.02, q), SUN, stroke=26) if t > ask and t < ask + .62 else None
    vignette(c, .45)
def s_food(c, t, u, d):
    s_box(c, t, u, d, False, food.at(8) - .06, food.t0); k = t - food.at(1) + .03
    if 0 < k < .55: cross(c, CX, 640, 170, k)
def s_far(c, t, u, d):
    """The box here, the tent way over there."""
    k = ease(ramp(u, .02, .62)); 
    with Cam(c, 1.0 + .05 * u / d, CX, 1000):
        blit(c, camp('night'), -110, 0); moon(c, 240, 430, 60); glow(c, 760, 1030, 190, SUN, .7); tent_out(c, 760, 1056, 118, t, .8, shade=.3); bear_stand(c, 842, 1060, 142, t, lit=.32, head_=dict(look=(-1.4, .6), eyes=.8)); foodbox(c, 330, 1500, 620, 0.0)
        P = [(420, 1130 + 0), (560, 1090), (700, 1062)]; n = 11
        for i in range(n):
            v = i / (n - 1)
            if v <= k: x, y = lerp(470, 715, v ** .8), lerp(1190, 1066, v ** .8); s_ = lerp(15, 5, v); oval(c, x, y, s_ * 1.5, s_ * .7); fillc(c, SUN)
        q = out_back((u - .22) / .26, 1.8)
        if q > .02:
            with Cam(c, max(.02, q), 700, 760, rot=-.05): rr(c, 470, 690, 460, 140, 34); fill_stroke(c, PAPER, 15); text(c, '100 YARDS', 700, 792, 84, INK)
    vignette(c, .45)
def s_tube(c, t, u, d):
    """One question, one tube."""
    q = out_back(u / .28, 1.5); vgrad(c, [(0, '15606A'), (.5, '2BB5A8'), (1, '0E3A4C')]); [poly(c, [(CX, 800), (CX + 1900 * math.cos(i * .3927 + t * .12), 800 + 1900 * math.sin(i * .3927 + t * .12)), (CX + 1900 * math.cos(i * .3927 + .19 + t * .12), 800 + 1900 * math.sin(i * .3927 + .19 + t * .12))]) or fillc(c, (1, 1, 1), .07) for i in range(16)]
    with Cam(c, max(.02, q), CX, 800, rot=-.18 + .05 * math.sin(t * 4)): toothpaste(c, CX - 20, 800, 800, 0, ease(ramp(u, .2, .8)))
    vignette(c, .45)
def s_sniff(c, t, u, d):
    """The bear and the smell of mint."""
    k = ease(u / d); sm = t > tooth.at(7) - .08
    with Cam(c, 1.0 + .07 * k, CX, 860):
        blit(c, camp('night'), -110, -40); wash(c, (.03, .02, .12), .34); glow(c, CX, 800, 820, rgb('7FE0D0'), .26); bear_head(c, 610, 800, 320, smile=0, look=(-1.3, 1.0), nose_=t * 1.4, mouth=.45 if sm else 0, soft=1 if sm else 0, ear=t * 2, lit=.95, tilt=-.10 + .03 * math.sin(t * 6)); toothpaste(c, 250, 1105, 420, .38, .8)
        for i in range(4): v = (t * .8 + i / 4) % 1; x, y = lerp(330, 520, v), lerp(1010, 880, v); c.new_path(); c.move_to(x - 60, y); c.curve_to(x - 30, y - 46, x + 6, y + 36, x + 46, y - 12); c.set_source_rgba(.75, .96, .88, .9 * math.sin(math.pi * v)); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        if sm:
            q = out_back((t - tooth.at(7) + .08) / .24, 2); c.save(); c.translate(250, 440 + 8 * math.sin(t * 5)); c.scale(max(.02, q), max(.02, q)); bubble(c, 0, 0, 300, 230, (190, 190), r=110, think=True); ic_apple(c, 0, 0, 165); c.restore()
    vignette(c, .5)
def s_box2(c, t, u, d): s_box(c, t, u, d, True, tooth.at(13) + .02)

# ---- talk ----
def s_lamp(c, t, u, d):
    """Click."""
    on = t > talk.at(3) - .04; k = ease(ramp(t, talk.at(3) - .04, talk.at(3) + .10)) * (1 if not .10 < t - talk.at(3) < .15 else .6)
    with Cam(c, punch(u, .03) + .04 * u / d, CX, 880):
        tent_back(c, t, .24 + .20 * k, k); lx, ly = 905, 700
        if k > .01: glow(c, lx, ly, 900, SUN, .40 * k)
        dim(c, .40 * (1 - k)); bagged(c, 400, 940, 225, t, mood='scared' if not on else 'smug', look=(.9, -.2), k=lerp(.45, 1, k), shiver=.4 * (1 - k)); arm3(c, (400 + 184, 1334), (742, 1130), (lx - 20, ly - 16), 225); lantern(c, lx, ly + 124, 240, k); c.arc(lx, ly - 34, 54, 0, 2 * math.pi); fill_stroke(c, EMBER, 20)
    wash(c, (1, .95, .8), .45 * (1 - (t - talk.at(3) + .04) / .16)) if on and t < talk.at(3) + .12 else None; vignette(c, lerp(.75, .45, k))
def s_firm(c, t, u, d):
    """Calm and firm: a flat, steady line."""
    with Cam(c, 1.02 + .05 * u / d, CX, 880):
        tent_back(c, t, .44, 1.0); glow(c, 900, 700, 800, SUN, .34); bagged(c, CX - 70, 960, 250, t, mood='smug', look=(.6, -.1), talk=.15 + .8 * abs(math.sin(t * 9)), hands=((-1.35, 2.2), (1.35, 2.2))); q = out_back(u / .26, 1.6)
        with Cam(c, max(.02, q), 690, 520, rot=.02): bubble(c, 610, 500, 720, 200, (560, 720)); text(c, 'HELLO, BEAR.', 610, 535, 104, INK)
    vignette(c, .45)
def his_shadow(c, t, wave=1.0):
    """His outline on the lit tent wall, talking with his hands. Drawn in tent_out's space."""
    B = (.36, .14, .08); w = .5 + .5 * math.sin(t * 7); c.save(); c.translate(0, -30); rr(c, -120, -150, 240, 260, 90); fillc(c, B, .80); c.arc(0, -215, 88, 0, 2 * math.pi); fillc(c, B, .80); c.new_path(); c.move_to(-92, -240); c.curve_to(-86, -345, 86, -345, 92, -240); c.line_to(170, -226); c.line_to(170, -204); c.line_to(-92, -214); c.close_path(); fillc(c, B, .80); line(c, [(-90, -90), (-190, -110 - 40 * w), (-170, -210 - 70 * w)], 46, B, .80); line(c, [(90, -90), (185, -70), (230, -150 - 50 * (1 - w))], 46, B, .80); c.restore()
def s_person(c, t, u, d):
    """What the bear thinks is in there."""
    a, b = talk.at(13) - .06, talk.at(16) - .04
    with Cam(c, 1.0 + .06 * ease(u / d), 600, 1000):
        outside(c, t, glow_=1.0, lit=.80, head_=dict(look=(-1.5, .7), ear=t, tilt=-.08, nose_=t, smile=0), inside=lambda c: his_shadow(c, t), moon_=None); x, y = 420, 560; q = out_back(u / .26, 1.5); z = out_back((t - a) / .22, 1.8) if t > a else 1
        with Cam(c, max(.02, q), 700, 700): bubble(c, x, y, 560, 340, (800, 742), r=150, think=True)
        if q > .5:
            if t < a: burrito(c, x, y, 330 * min(1, q), t)
            else: person_card(c, x - (120 if t > b else 0), y, .94 if t > b else 1.12, max(.02, z))
            if t > b: k = out_back((t - b) / .22, 1.8); burrito(c, x + 140, y + 6, 215 * max(.02, k), t); cross(c, x + 140, y, 74, t - b - .22)
    vignette(c, .45)
def person_card(c, x, y, s, z):
    head(c, x, y + 10, 104 * s * z, mood='happy', halo=False, sun=0); c.arc(x + 100 * s, y - 86 * s, 46 * s * z, 0, 2 * math.pi); fill_stroke(c, rgb('39C46D'), 11); line(c, [(x + 80 * s, y - 86 * s), (x + 96 * s, y - 68 * s), (x + 124 * s, y - 104 * s)], 14 * z, PAPER)

# ---- one o'clock ----
def s_taller(c, t, u, d):
    """The shadow grows until its head leaves the top of the tent."""
    k = ease(ramp(t, stand.at(3), stand.at(6) + .30)); r = 4 * k * noise(t * 8)
    with Cam(c, 1.02 + .06 * u / d, 540, 760, r, 0):
        tent_in(c, t, .95, lambda c: bear_stand(c, 548, 1330 + 60 * k, lerp(790, 1120, k), t, arms=.9 * k, flat=SH, wide=lerp(1, .92, k)), sway=1); bag_top(c, t, .55, breathe=t * 2.4)
    head(c, 540, lerp(1770, 1850, k), 215, face=False, halo=False, tilt=.03 * math.sin(t * 9) * k); vignette(c, .55)
def s_notattack(c, t, u, d):
    """From the grass, looking up: she is only smelling the air."""
    with Cam(c, 1.0 + .06 * u / d, CX, 1000):
        blit(c, camp('night'), -110, 180); c.save(); c.rectangle(-60, -60, W + 120, 250); g = cairo.LinearGradient(0, -60, 0, 190); g.add_color_stop_rgb(0, *rgb('0B0A2A')); g.add_color_stop_rgb(1, *rgb('0B0A2A')); c.set_source(g); c.fill(); c.restore(); moon(c, 250, 470, 88); bear_stand(c, 620, 1640, 1180, t, arms=.35, lit=.66, head_=dict(look=(-.4, -1.2), nose_=t * 1.5, ear=t * 2, smile=0, tilt=.05 * math.sin(t * 2.2)))
        for i in range(4): v = (t * .75 + i / 4) % 1; x, y = lerp(150, 520, v), lerp(820, 700, v); c.new_path(); c.move_to(x - 70, y); c.curve_to(x - 30, y - 50, x + 10, y + 40, x + 60, y - 14); c.set_source_rgba(1, .90, .62, .75 * math.sin(math.pi * v)); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        q = out_back((t - stand.at(9)) / .24, 1.9)
        if t > stand.at(9):
            with Cam(c, max(.02, q), 300, 1120, rot=-.07): rr(c, 90, 1030, 420, 160, 40); fill_stroke(c, rgb('39C46D'), 16); text(c, 'NOT MAD', 300, 1142, 92, PAPER)
    vignette(c, .45)
def s_curious(c, t, u, d):
    k = ease(u / d); q = out_back((t - stand.at(17) + .04) / .26, 2)
    with Cam(c, 1.0 + .10 * k, CX, 860):
        blit(c, camp('night'), -110, -40); wash(c, (.03, .02, .12), .26); glow(c, CX, 820, 800, rgb('B9A6FF'), .30); bear_head(c, CX, 830, 390, look=(.9 * math.sin(t * 1.9), .35), tilt=.16 * math.sin(t * 1.9), nose_=t * 1.2, ear=t * 2.4, brow=.8, lit=.95, blink=1 if .9 < u < 1.0 else 0)
        if t > stand.at(17) - .04: [text(c, '?', x, y + 14 * math.sin(t * 5 + i), z * max(.02, q), SUN, stroke=22) for i, (x, y, z) in enumerate(((170, 560, 250), (930, 500, 200)))]
    vignette(c, .5)
def s_what(c, t, u, d):
    """Curious about what? (Look at the end of the sleeping bag.)"""
    lk = math.sin(t * 4.6); wg = 16 * math.sin(t * 26) * ease(ramp(u, .95, 1.05)) * (1 - ease(ramp(u, 1.45, 1.6)))
    with Cam(c, punch(u, .04) + .05 * u / d, CX, 860):
        tent_back(c, t, .42, .9); glow(c, 860, 520, 700, SUN, .30); hanging_lantern(c, 820, 500, 150, 1.0, t); bust_ = dict(mood='shock' if u > .4 else 'calm', look=(1.1 * lk, -.8 - .3 * abs(lk)), halo=False, tilt=.05 * lk); head(c, 270, 800, 165, **bust_); bagfront(c, 270, 960, t); lump(c, t, 690 + wg, 1190, .92, s=1.06)
        [text(c, '?', x, y + 10 * math.sin(t * 6 + i), z * max(.03, out_back((u - .35 - .12 * i) / .22, 2)), SUN, stroke=18) if u > .35 + .12 * i else None for i, (x, y, z) in enumerate(((90, 560, 170), (500, 600, 140)))]
    vignette(c, .5)
def lump(c, t, x, y, k=1.0, wake=0.0, col=1.0, s=1.0):
    """The far end of the sleeping bag, with something under it that breathes."""
    b = 1 + .035 * math.sin(t * 2.6); q = lambda v: mix(rgb('0E1026'), v, col); c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-430, 40); c.curve_to(-420, -60, -330, -120, -230, -128); c.curve_to(-160, -240 * k * b, 40, -270 * k * b, 130, -190 * k * b); c.curve_to(210, -160, 262, -70, 262, 40); c.close_path(); fill_stroke(c, q(BAG), 18)
    for i in range(4): xx = -330 + i * 140; h = (118, 176, 218, 168)[i] * b; c.new_path(); c.move_to(xx, 34); c.curve_to(xx - 26, -h * .4, xx - 14, -h * .8, xx + 10, -h * .92); c.set_source_rgb(*q(BAG_D)); c.set_line_width(12); c.stroke()
    c.restore()

# ---- run ----
def s_hop(c, t, u, d):
    k = u / d; stop = t > run.at(4) - .04; tt = (run.at(4) - .04 if stop else t) * 9
    with Cam(c, 1.02, CX, 900, 8 * noise(t * 12) * (not stop)):
        tent_in(c, t, .8, lambda c: bear_stand(c, 548, 1330, 806, t, flat=SH), zip_=0); x = lerp(860, 420, ramp(t, run.t0 - .1, run.at(4))); hopper(c, x, 1330, 560, tt, None, mood='scared', look=(-1, 0)); [line(c, [(x + 210 + 30 * i, 900 + 110 * i), (x + 330 + 30 * i, 900 + 110 * i)], 13, PAPER, .6) for i in range(3)] if not stop else None
        cross(c, x, 1000, 200, t - run.at(4) + .04)
    wash(c, (1, .2, .2), .30 * (1 - (t - run.at(4) + .04) / .16)) if stop and t < run.at(4) + .12 else None; vignette(c, .5)
def s_race(c, t, u, d):
    """Lane 1, lane 2, lane 3."""
    z = t * 1500; vgrad(c, [(0, '7CC4F2'), (1, 'DDF3FF')], 0, 700); c.arc(880, 400, 80, 0, 2 * math.pi); fillc(c, 'FFF3B0'); glow(c, 880, 400, 330, SUN_L, .6)
    for i in range(4): x = (i * 420 - z * .10) % 1700 - 300; [(c.arc(x + dx, 470 + dy, r_, 0, 2 * math.pi), fillc(c, (1, 1, 1), .9)) for dx, dy, r_ in ((0, 0, 50), (56, -22, 62), (120, 2, 48))]
    c.rectangle(-20, 580, W + 40, 130); fillc(c, 'B4532A'); R = random.Random(4); W2 = 1400     # the stand and the crowd
    for i in range(92): x = (i * 15.2 * 1.0 + R.uniform(-4, 4) - z * .22) % W2 - 160; y = 606 + (i % 3) * 34 - 9 * abs(math.sin(t * 9 + i)); c.arc(x, y, 19, 0, 2 * math.pi); fillc(c, (rgb('FFC23D'), rgb('F2578A'), rgb('6C8DEB'), rgb('F4F2FF'), rgb('5CF08A'))[i % 5])
    c.rectangle(-20, 694, W + 40, 34); fill_stroke(c, PAPER, 12); [(poly(c, [((i * 120 - z * .35) % 1440 - 200, 698), ((i * 120 - z * .35) % 1440 - 140, 698), ((i * 120 - z * .35) % 1440 - 140, 724), ((i * 120 - z * .35) % 1440 - 200, 724)]), fillc(c, rgb('F0283C'))) for i in range(12)]
    c.rectangle(-20, 734, W + 40, H); fillc(c, 'E0A566'); [line(c, [(-20, y), (W + 20, y)], 12, PAPER) for y in (740, 925, 1222, 1480)]; [line(c, [((i * 230 - z) % 1840 - 380, y), ((i * 230 - z) % 1840 - 260, y)], 9, rgb('B9783E'), .8) for i in range(8) for y in (790 + (i * 67) % 110, 960 + (i * 53) % 230, 1260 + (i * 71) % 190)]
    ph = t * 17; k = ease(u / d); c.save(); horse_side(c, 560 + 40 * math.sin(t * 2.2), 900, 470, ph, '1'); c.restore(); bear_side(c, 560 + 50 * math.sin(t * 2.0 + 2) + 40 * k, 1196, 470, ph + 1.2, 1.0, num='2', mouth=.8)
    for y, x0 in ((900, 360), (1196, 350)): [puff(c, x0 - 230 * ((t * 2.2 + i / 6) % 1), y - 40 * ((t * 2.2 + i / 6) % 1), 16 + 36 * ((t * 2.2 + i / 6) % 1), rgb('F4D9A8'), .7 * (1 - (t * 2.2 + i / 6) % 1)) for i in range(6)]
    hopper(c, lerp(330, 140, k), 1640, 330, t * 11, '3', mood='scared', look=(1, -.6)); vignette(c, .25)
def s_climb(c, t, u, d):
    """His tree is also her tree."""
    k = ease(u / d); cy = lerp(1230, 1060, k); p = t * 9
    with Cam(c, 1.0 + .05 * k, CX, 900):
        vgrad(c, [(0, '0B0A2A'), (.5, '3C2F86'), (1, '6A50A8')]); [(c.arc((i * 197) % 1080, 90 + (i * 131) % 1100, 1.6 + i % 3 * .8, 0, 2 * math.pi), fillc(c, (1, 1, 1), .8)) for i in range(60)]; moon(c, 860, 470, 82)
        for i in range(9): pine(c, 30 + i * 128, 2080, 520 + 90 * (i % 3), mix(rgb('2A2460'), rgb('4C3C92'), .3 * (i % 2)), i)
        c.new_path(); c.move_to(470, -40); c.line_to(610, -40); c.line_to(660, H + 40); c.line_to(420, H + 40); c.close_path(); fill_stroke(c, rgb('7A4A3A'), 20); [line(c, [(482 + (i * 37) % 110, 60 + i * 120), (478 + (i * 41) % 110, 130 + i * 120)], 9, INK, .4) for i in range(16)]
        for y, w_, sd in ((560, 300, -1), (430, 260, 1), (820, 280, 1)): line(c, [(540, y + 30), (540 + sd * w_, y - 30)], 44, INK); line(c, [(540, y + 30), (540 + sd * w_, y - 30)], 24, rgb('7A4A3A')); [pine_twig(c, 540 + sd * (w_ - 40 + 30 * j), y - 34 - 10 * j, 130, sd) for j in (0, 1)]
        # him, hugging the top; then her, right behind
        sticker(c, (260, 300, 860, 900), lambda c: hero(c, 540, 800, 400, feet=((-.13, -.10), (.13, -.10)), hands=((-.17, .06), (.17, .06)), crouch=.35, mood='shock', look=(.1, 1.2)), rim=(.8, .78, 1), w=4, a=.35)
        for sd, off in ((-1, 0), (1, math.pi)): a = 60 * math.sin(p + off); line(c, [(540 + sd * 130, cy + 300), (540 + sd * 190, cy + 390 + a * .4), (540 + sd * 78, cy + 450 + a * .4)], 104, INK); line(c, [(540 + sd * 130, cy + 300), (540 + sd * 190, cy + 390 + a * .4), (540 + sd * 78, cy + 450 + a * .4)], 74, mix(BEAR, BEAR_D, .3))
        c.new_path(); c.move_to(540, cy + 40); c.curve_to(720, cy + 60, 740, cy + 280, 690, cy + 410); c.curve_to(640, cy + 460, 440, cy + 460, 390, cy + 410); c.curve_to(340, cy + 280, 360, cy + 60, 540, cy + 40); c.close_path(); fill_stroke(c, mix(BEAR, BEAR_D, .10), 20)
        for sd, off in ((-1, math.pi), (1, 0)): a = 60 * math.sin(p + off); P = [(540 + sd * 140, cy + 150), (540 + sd * 226, cy + 60 + a * .5), (540 + sd * 96, cy - 50 + a * .6)]; line(c, P, 100, INK); line(c, P, 70, mix(BEAR, BEAR_D, .2)); claws(c, P[2][0], P[2][1] - 40, 22, 4, 30, INK, down=False)
        bear_head(c, 540, cy + 40, 150, look=(0, -1.4), mouth=.5, soft=1, lit=1.0, ear=t)
    vignette(c, .45)
def pine_twig(c, x, y, s, sd): c.save(); c.translate(x, y); c.scale(sd, 1); c.rotate(-.12); c.new_path(); c.move_to(-s * .55, s * .10); [(c.line_to(-s * .55 + s * .24 * i + s * .10, -s * (.42 - .05 * i)), c.line_to(-s * .55 + s * .24 * i + s * .22, -s * (.14 - .01 * i))) for i in range(5)]; c.line_to(s * .85, s * .06); [(c.line_to(s * .72 - s * .24 * i, s * (.34 + .03 * i)), c.line_to(s * .58 - s * .24 * i, s * .15)) for i in range(5)]; c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('2F6A5A'), 14); c.restore()

# ---- the talk ----
def ic_case(c, x, y, s): c.save(); c.translate(x, y); c.scale(s, s); rr(c, -.16, -.40, .32, .2, .06); c.set_source_rgb(*INK); c.set_line_width(.09); c.stroke(); rr(c, -.46, -.28, .92, .66, .10); fill_stroke(c, rgb('B4683E'), .075); line(c, [(-.46, .02), (.46, .02)], .06, INK); rr(c, -.08, -.06, .16, .16, .03); fill_stroke(c, SUN, .05); c.restore()
def ic_heart(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in (-1, 1): c.save(); c.translate(k * .055, 0); c.rotate(k * .10); c.new_path(); c.move_to(0, -.18); c.curve_to(k * .10, -.44, k * .52, -.40, k * .46, -.06); c.curve_to(k * .42, .14, k * .16, .28, 0, .42); c.line_to(k * .07, .22); c.line_to(-k * .02, .10) if k > 0 else c.line_to(.02, .10); c.line_to(k * .06, -.04); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('F0283C'), .065); c.restore()
    c.restore()
def dots(c, x, y, s, t): [(c.arc(x + (i - 1) * s * .5, y - s * .16 * max(0, math.sin(t * 8 - i)), s * .15, 0, 2 * math.pi), fillc(c, INK)) for i in range(3)]
def s_chat(c, t, u, d):
    """All of it comes out."""
    B = ((330, 640, 250, 180, chat.t0 + .05, dots), (190, 590, 240, 220, chat.at(9) - .10, None), (500, 500, 250, 230, chat.at(11) - .12, None))
    with Cam(c, 1.0 + .06 * ease(u / d), 560, 960):
        outside(c, t, glow_=1.0, lit=.80, head_=dict(look=(-1.5, .8), ear=t, tilt=-.10 - .04 * math.sin(t * 2), brow=.9 if t > chat.at(10) else .2, blink=1 if 1.5 < u < 1.6 else 0), inside=lambda c: his_shadow(c, t), moon_=None)
        for i, (x, y, w, h, t0, _) in enumerate(B):
            q = out_back((t - t0) / .24, 1.8)
            if t > t0 and not (i == 0 and t > chat.at(9) - .10):
                with Cam(c, max(.02, q), 420, 1000): bubble(c, x, y + 6 * math.sin(t * 3 + i), w, h, ((330, 905), (330, 905), (430, 905))[i], r=60); (dots(c, x, y, 110, t) if i == 0 else ic_case(c, x, y, 150) if i == 1 else ic_heart(c, x, y, 165))
    vignette(c, .45)
def s_sits(c, t, u, d):
    """Best listener he has ever had."""
    k = ease(ramp(t, chat.at(13) - .1, chat.at(14) + .25)); nod = .05 * math.sin(t * 4.2) * k
    with Cam(c, punch(u, .04) + .05 * u / d, 640, 1040):
        blit(c, camp('night'), -110, 0); tent_out(c, 250, 1392, 760, t, 1.0, shade=.42, inside=lambda c: his_shadow(c, t)); glow(c, 660, 1100, 620, SUN, .24); c.save(); c.translate(790, 1400); c.scale(1, .16); glow(c, 0, 0, 380, (0, 0, .04), .8); c.restore()
        if k < .5: bear_stand(c, 790, 1400 + 40 * k, lerp(860, 660, k * 2), t, lit=.86, wide=1 + .10 * k, head_=dict(look=(-1.4, .5)))
        else: bear_sit(c, 790, 1400, lerp(640, 690, (k - .5) * 2), t, lit=.90, cheek=True, head_=dict(look=(-1.5, .1), tilt=.10 + nod, brow=.6, blink=1 if 1.0 < u < 1.12 else 0))
        [puff(c, 790 + (i - 4) * 80, 1404 - 30 * math.sin(i), 20 + 50 * (k - .5), rgb('8C7BD0'), .6 * (1 - k)) for i in range(9)] if .5 < k < .98 else None; flies(c, t, 12, 9)
    vignette(c, .45)

# ---- four o'clock ----
def s_frost(c, t, u, d):
    k = ease(u / d)
    with Cam(c, 1.02 + .05 * k, CX, 880):
        tent_back(c, t, .30, .10, frost_=.55 + .45 * k); wash(c, (.25, .45, .85), .22); bagged(c, CX, 900, 235, t, shiver=1.0, mood='cold', look=(.2, 0), top=1.20, k=.85); breath(c, CX + 40, 1040, 170, t, 1.1, .9)
    snow(c, t * .3, .05, .25, .25, (0,)); vignette(c, .5)
def s_feet(c, t, u, d):
    """The one warm thing in the tent."""
    k = ease(ramp(t, cold.at(10) - .1, cold.t1)); q = out_back((t - cold.at(11)) / .25, 2)
    with Cam(c, 1.0 + .12 * ease(u / d), 600, 1000):
        tent_back(c, t, .30, .06, frost_=.8); wash(c, (.25, .45, .85), .20); head(c, 190, 850, 118, mood='shock' if t > cold.at(10) else 'calm', look=(1.3, .7), halo=False, tilt=.05); bagfront(c, 190, 960, t); glow(c, 660, 1010, 560, EMBER, .10 + .42 * k); lump(c, t, 660, 1195, 1.25, s=1.12); [heatwave(c, 520 + i * 130, 820 - 20 * (i % 2), t + i * .3, .9 * k) for i in range(3)]
        if t > cold.at(11): text(c, '?', 860, 760 + 12 * math.sin(t * 5), 230 * max(.02, q), SUN, stroke=22)
    vignette(c, .5)
def bagfront(c, x, y, t): c.new_path(); c.move_to(x - 230, 1240); c.curve_to(x - 230, y + 60, x - 130, y + 30, x, y + 34); c.curve_to(x + 130, y + 30, x + 240, y + 70, x + 260, 1240); c.close_path(); fill_stroke(c, BAG, 16); c.new_path(); c.move_to(x - 190, y + 74); c.curve_to(x - 90, y + 30, x + 90, y + 30, x + 200, y + 80); c.set_source_rgb(*INK); c.set_line_width(48); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke_preserve(); c.set_source_rgb(*BAG_L); c.set_line_width(24); c.stroke()
def heatwave(c, x, y, t, a):
    if a > .02: c.new_path(); [c.line_to(x + 24 * math.sin(j * .55 - t * 5), y - j * 11) for j in range(15)]; c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, .62, .30, a); c.set_line_width(17); c.stroke()

# ---- sunrise ----
def s_sunup(c, t, u, d):
    k = out_cubic(u / d * 1.1); q = ease((u + .1) / .5)
    with Cam(c, 1.0 + .06 * k, CX, 1000):
        blit(c, camp('night'), -110, 0); blit(c, camp('dawn'), -110, 0, q); c.save(); c.rectangle(-60, -60, W + 120, 1064); c.clip(); sy = lerp(1060, 760, k); glow(c, 330, sy, 760, SUN_L, .9 * k); rays(c, 330, sy, t, .14 * k); c.arc(330, sy, 96, 0, 2 * math.pi); fillc(c, 'FFF6D8', q); c.restore()
        for i in range(24): x = i * 48 - 10; pine(c, x, 1030, 110 + 50 * (i % 3), mix(rgb('76589A'), rgb('FFB487'), .20), i)
        tent_out(c, 330, 1400, 620, t, 0, shade=.04); c.save(); c.translate(770, 1408); c.scale(1, .16); glow(c, 0, 0, 340, (.15, .08, .2), .6); c.restore(); bear_sit(c, 770, 1408, 600, t, lit=1.0, cheek=True, head_=dict(look=(-1.5, .1), tilt=.10, blink=1 if .55 < u < .8 else 0, brow=.5))
    vignette(c, .28)
def rays(c, x, y, t, a, n=16, col=SUN_L, r1=1900):
    for i in range(n): q = i * 2 * math.pi / n + t * .05; poly(c, [(x, y), (x + r1 * math.cos(q), y + r1 * math.sin(q)), (x + r1 * math.cos(q + .17), y + r1 * math.sin(q + .17))]); fillc(c, col, a)
def s_yawn(c, t, u, d):
    """Down at the bottom of the bag."""
    op = ease(ramp(t, sun.at(12), sun.at(14))); up = out_back(ramp(t, sun.at(14) - .06, sun.at(14) + .34), 1.3); y_ = ease(ramp(t, sun.at(15) - .04, sun.at(15) + .28)) * (1 - ease(ramp(t, sun.t1 + .22, sun.t1 + .55))); wig = 10 * math.sin(t * 13) * op * (1 - up)
    with Cam(c, 1.0 + .16 * ease(u / d), 600, 960):
        tent_back(c, t, .62, .10, dawn=1.0); glow(c, 700, 620, 900, SUN_L, .45); hx = 170; head(c, hx, 800, 120, mood='shock' if t > sun.at(12) else 'tired', look=(1.4, .8), halo=False, tilt=.04); bagfront(c, hx, 915, t)
        if up > 0:
            c.save(); c.rectangle(-60, -60, W + 120, 1135 + 60); c.clip(); cy = lerp(1230, 800, up); oval(c, 690 + wig, cy + 300, 158, 200); fill_stroke(c, rgb('8E5A3A'), 17); bear_head(c, 690 + wig, cy - 34 * y_, 192, cub=True, mouth=.95 * y_, blink=1 if y_ > .15 or t < sun.at(14) + .5 else 0, tilt=.12 * y_, look=(-.6, 0)); c.restore()
        lump(c, t * (1 + op), 690 + wig, 1240, lerp(1.25, .72, up), s=1.12)
        if up > 0:       # the zipped end lies open round its neck
            c.new_path(); c.move_to(500, 1090); c.curve_to(560, 1150, 820, 1150, 884, 1086); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*INK); c.set_line_width(56); c.stroke_preserve(); c.set_source_rgb(*BAG_L); c.set_line_width(30); c.stroke()
        if y_ > .3: [line(c, [(690 + sd * 250, 700 + 60 * i), (690 + sd * (310 + 20 * i), 676 + 74 * i)], 14, PAPER, y_) for sd in (-1, 1) for i in (0, 1, 2)]
    vignette(c, .35)
def s_cub(c, t, u, d):
    q = out_back(u / .28, 1.5)
    with Cam(c, punch(u, .08) + .05 * u / d, CX, 860):
        tent_back(c, t, .66, .12, dawn=1.0); glow(c, CX, 780, 900, SUN_L, .5); rays(c, CX, 800, t, .10); cub_sit(c, CX, 1230, 760 * (.9 + .1 * q), t, wave=ease(ramp(u, .15, .4)), head_=dict(look=(0, .2), tilt=.08 * math.sin(t * 5), blink=1 if .5 < u < .58 else 0))
    vignette(c, .32)
def s_dusk(c, t, u, d):
    """Last night, ten to nine."""
    k = ease(ramp(u, .15, d * .92)); br = 26 * math.sin(t * 26)
    with Cam(c, 1.0 + .05 * u / d, CX, 1000):
        blit(c, camp('dusk'), -110, 0); tent_out(c, 730, 1196, 620, t, .30, shade=.20, open_=1.0); cx = lerp(1010, 742, k); wd = lerp(1, .55, ease(ramp(k, .75, 1)))
        c.save(); c.rectangle(0 if k < .7 else 560, 0, W, H); c.clip(); cubwalk(c, cx, 1214, 250 * wd, t * 11 * (k < 1), a=1 - ease(ramp(k, .90, 1.0))); c.restore()
        bust(c, 260, 940, 190, t, mood='happy', look=(-.5, 0), hands=((-1.0, 3.2), (.45, 2.6)), bends=(1, 1), front=(True, False)); toothbrush(c, 330 + br, 1040, 270, math.pi + .05); [(c.arc(262 + math.cos(a) * 46, 1040 + math.sin(a) * 25, 17 + 5 * math.sin(t * 9 + i), 0, 2 * math.pi), fill_stroke(c, (1, 1, 1), 6)) for i, a in enumerate((.2, 1.0, 1.9, 2.8, 3.6))]; arm3(c, (416, 1272), (560, 1190), (446 + br, 1058), 190)
    wash(c, (1, .82, .55), .10); vignette(c, .45, (.10, .03, .12))
def cubwalk(c, x, y, s, ph, a=1.0):
    """The cub from behind, on its way in. x,y: ground; s: height."""
    c.push_group(); F, FD = rgb('8E5A3A'), rgb('653A26'); c.save(); c.translate(x, y); c.scale(s, s); lw = .035; w = .06 * math.sin(ph); c.rotate(w)
    for k in (-1, 1): oval(c, k * .20, -.07 - .06 * max(0, k * math.sin(ph)), .13, .10); fill_stroke(c, mix(F, FD, .3), lw)
    [(c.arc(k * .22, -.80, .13, 0, 2 * math.pi), fill_stroke(c, F, lw)) for k in (-1, 1)]; oval(c, 0, -.62, .30, .26); fill_stroke(c, F, lw); oval(c, 0, -.34, .37, .33); fill_stroke(c, F, lw); c.arc(0, -.30, .085, 0, 2 * math.pi); fill_stroke(c, mix(F, PAPER, .25), lw); c.restore(); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def s_mom(c, t, u, d):
    """The window. She has been listening the whole time."""
    k = ease(ramp(t, mom.at(4) - .1, mom.at(5) + .35)); 
    def win(c): blit(c, camp('dawn'), -110, -120); glow(c, 540, 760, 420, SUN_L, .6); bear_head(c, 540, lerp(1120, 905, out_back(ramp(u, .05, .45), 1.1)), 168, look=(0, .7), blink=1 if 1.0 < u < 1.1 else 0, brow=.5, ear=t)
    with Cam(c, 1.30 + .34 * ease(u / d), 540, 850): tent_in(c, t, .95, None, dawn=1.0, window=win); bag_top(c, t, 0, 1.0)
    head(c, 330, 1700, 190, face=False, halo=False, tilt=-.04); cub_top(c, 700, 1740, t); vignette(c, .38)
def cub_top(c, x, y, t):
    F = rgb('8E5A3A'); [(c.arc(x + k * 92, y - 92 + 4 * math.sin(t * 5 + k), 50, 0, 2 * math.pi), fill_stroke(c, F, 15)) for k in (-1, 1)]; c.arc(x, y, 138, 0, 2 * math.pi); fill_stroke(c, F, 16); oval(c, x, y - 100, 70, 24); fillc(c, rgb('653A26'), .5)
def s_four(c, t, u, d):
    """The list, finished."""
    k = ramp(u, .06, .30); r = ease(ramp(u, .42, .80)); rows = [(lab, ic, 1, 1, 0) for lab, ic in ROW] + [('HER BABY', ic_cub, k, 0, r)]
    with Cam(c, 1.0 + .12 * ease(u / d), CX, rowy(3, 4) - 60): page(c, t, rows, z=1.0)
def s_end(c, t, u, d):
    """Him, the cub, and the door."""
    zz = ease(ramp(t, end.t1 + .35, TOTAL - .12)); k = ease(u / d)
    with Cam(c, 1.0 + .08 * k, 540, 820, 4 * noise(t * 9) * zz):
        tent_in(c, t, .95, lambda c: bear_stand(c, 400, 1330, 800 + 50 * zz, t, flat=(.42, .16, .12), arms=.7 * zz), dawn=1.0, zip_=.05 + .55 * zz, sway=2 * zz); hx = 735
        bagged(c, hx, 800, 160, t, top=2.35, mood='shock' if t > end.at(1) else 'calm', look=(0, 0) if zz < .1 else (-1.0, .2)); cub_sit(c, hx, 1352, 420, t, wave=0, head_=dict(look=(-.8 if zz > .1 else .2, -.4), soft=1 if u < .9 else 0, tilt=.06 * math.sin(t * 3)))
        for sd in (-1, 1): arm3(c, (hx + sd * 131, 1080), (hx + sd * 212, 1190), (hx + sd * 92, 1262), 160)
    vignette(c, .36)
    if t > TOTAL - .07: c.set_source_rgb(.05, .02, .06); c.paint()

SHOTS = [(0, s_wall), (hook.at(7) - .08, s_quiet), (call.t0 - .06, s_night), (call.at(6) - .06, s_stays), (call.at(10) - .08, s_list), (title.t0 - .06, s_title), (food.t0 - .06, s_food), (food.at(9) - .06, s_far), (food.at(12) - .02, s_cross1), (tooth.t0 - .05, s_tube), (tooth.at(1) - .06, s_sniff), (tooth.at(9) - .06, s_box2), (tooth.at(15) - .02, s_cross2),
         (you.t0 - .06, s_ring), (talk.t0 - .08, s_lamp), (talk.at(6) - .06, s_firm), (talk.at(9) - .06, s_person), (stand.t0 - .08, s_taller), (stand.at(7) - .06, s_notattack), (stand.at(11) - .06, s_curious), (stand.at(18) - .08, s_what), (run.t0 - .08, s_hop), (run.at(5) - .06, s_race), (run.at(14) - .06, s_climb), (chat.t0 - .08, s_chat), (chat.at(12) - .08, s_sits),
         (cold.t0 - .08, s_frost), (cold.at(6) - .08, s_feet), (sun.t0 - .06, s_sunup), (sun.at(5) - .08, s_yawn), (cub.t0 - .06, s_cub), (cub.at(3) - .08, s_dusk), (mom.t0 - .10, s_mom), (mom.at(6) - .04, s_four), (end.t0 - .06, s_end)]
STARTS = [a for a, _ in SHOTS] + [TOTAL]; SHOT_I = {f.__name__: i for i, (_, f) in enumerate(SHOTS)}

def draw(c, t):
    c.set_source_rgb(*rgb('0B0A22')); c.paint(); SUNNY[0] = ease(ramp(t, sun.t0 + .3, sun.t0 + 1.4)) if not cub.at(3) - .08 <= t < mom.t0 - .10 else 0.0
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i])
    if f is not s_title and t < TOTAL - .07: night_clock(c, minute(t), M0, M1, 1.0, math.exp(-((t - sun.t0 - .2) * 2.2) ** 2) * 1.4)
    if t < TOTAL - .07: draw_caption(c, CH, t, hide=('title',))
    if sun.t0 - .06 <= t < sun.t0 + .10: wash(c, (1, .97, .86), .70 * (1 - (t - sun.t0 + .06) / .16))
    if cub.at(3) - .22 <= t < cub.at(3) + .04 or mom.t0 - .14 <= t < mom.t0: R = random.Random(int(t * 30)); [(c.rectangle(0, R.uniform(0, H), W, R.uniform(4, 26)), fillc(c, (1, 1, 1), R.uniform(.05, .22))) for _ in range(9)]

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
