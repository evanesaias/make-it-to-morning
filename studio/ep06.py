"""Episode 6: the last chair of the night stops with two people on it. One of them knows more than he says."""
import sys
from assets_ski import *
from assets_ski import _ski, HX0, HY0, GX0, GY0

PLAN = [('hook', 0, .16), ('call', .06, .10), ('huh', .10, .28), ('title', .06, .36), ('q1', .06, 1.36), ('a1', 0, .26), ('cold', .10, .14), ('pits', .06, .40), ('hug', .08, .34), ('sing', .10, .42), ('ask', .14, .14), ('slip', .14, .40), ('sun', .16, .44), ('jack', .08, .52), ('ride', .12, .34), ('turns', .10, .46), ('end', .10, 1.62)]
SAY['stranger'] = rgb('FFA98A')
L, TOTAL = timeline('ep06', PLAN)
CH = caption_chunks(L)
hook, call, huh, title, q1, a1, cold, pits, hug, sing, ask, slip, sun, jack, ride_, turns, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and ch['t0'] > hook.at(8) - .10: ch['col'] = EMBER
M0, M1 = 1258, 1876      # 8:58 PM to sunrise at 7:16
minute = clock([(0, 1258), (call.t0, 1258), (title.t0, 1259), (q1.t0, 1262), (a1.t0, 1263), (cold.t0 - .30, 1266), (cold.t0 + .06, 1380), (hug.t0, 1383), (hug.at(16) - .10, 1388), (hug.t1 + .22, 1556), (sing.t0, 1557), (ask.t0 - .32, 1566), (ask.t0 + .04, 1620), (slip.t1, 1623), (sun.t0 - .34, 1625), (sun.t0 + .04, 1876), (TOTAL, 1879)])
STOP = hook.at(2) + .05                       # the rope stops
OFF = [hook.at(5) - .06 + .115 * i for i in range(7)]      # the lights die, far to near
LV = end.t1 + .30                             # the lever moves
GO = LV + .46                                 # and so does the chair

# ---------------- pieces ----------------
def blit(c, s, x=0, y=0, a=1.0):
    """Like the kit's, but the edge rows go on past the picture, so a background that was moved never leaves a gap."""
    c.set_source_surface(s, x, y); q = c.get_source(); q.set_filter(cairo.FILTER_BILINEAR); q.set_extend(cairo.EXTEND_PAD); c.paint() if a >= .999 else c.paint_with_alpha(a)
def night_(c, a, col=(.03, .04, .17)): wash(c, col, a)
def back(c, t, tod='night', on=None, z=1.0, dy=0, dx=0, fx=540, fy=600):
    """The hill behind them. on(i): how bright lamp pair i is (0 far .. 5 near)."""
    with Cam(c, z, fx, fy, dx, dy):
        blit(c, hill(tod), -110, 0)
        if on: c.save(); c.translate(-110, 0); [lamp_light(c, v, sd, on(i // 2)) for i, (v, sd) in enumerate(LAMPS)]; c.restore()
        base(c, 540, 622, 150, on(-1) if on else 0.0, tod)
def flakes(c, t, a=.85, wind=.18, fall=.55, layers=(0, 1)): snow(c, t, wind, fall, a, layers)
def two(c, t, z=1.0, fx=540, fy=640, snow_=0.0, ice=0.0, tod='night', dark=.16, him=None, man=None, wind=.18, sway=1.0, bgz=1.0, sn=True, **k):
    """The usual picture of both. z, fx, fy: camera."""
    sw = .012 * math.sin(t * 1.25) * sway
    with Cam(c, 1 + (z - 1) * .45, fx, fy): back(c, t, tod, None, bgz, 30)
    if dark: night_(c, dark)
    if sn: flakes(c, t, .7, wind, .5, (0,))
    m = dict(ice=ice, t=t); m.update(man or {})
    with Cam(c, z, fx, fy): ride(c, 540, 1180, 1.0, t, sw + k.pop('sw', 0), him=him, man=m, snow_=snow_, **k)
    if sn: flakes(c, t + 3, .8, wind * 1.2, .6, (1,))
def puffs(c, x, y, r, t, per=1.6, a=.5): breath(c, x, y, r, t, per, a)
def note(c, x, y, s, col, rot=0.0, two_=False):
    """A music note."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); P = ((-.2, .4),) + (((.42, .30),) if two_ else ())
    for w, q in ((.20, INK), (.10, col)):
        [line(c, [(px + .19, py), (px + .19, py - .86)], w, q) for px, py in P]; line(c, [(P[0][0] + .19, P[0][1] - .86), ((P[1][0] + .19, P[1][1] - .86) if two_ else (.32, -.22))], w * 1.4, q)
    for px, py in P: oval(c, px, py, .25, .185, -.35); fill_stroke(c, col, .09)
    c.restore()
def rider_pose(t): return dict(mood='happy', blink=0)

# ---------------- eight fifty-eight ----------------
def glide(c, t, u, moving, zoom=1.0, tod='night', on=None, him=None, man=None, dark=0.0, j=0.0, sw=0.0, snow_=0.0, plaster=1.0, run=0.0):
    """The wide two-shot that opens and closes the film."""
    with Cam(c, zoom, 540, 900):
        back(c, t, tod, on, 1.16 - .05 * run, 34); night_(c, dark) if dark else None; flakes(c, t, .8, .18 + .5 * moving, .55, (0,))
        ride(c, 540, 1240 + 5 * math.sin(t * 9) * moving, .84, t, sw + .010 * math.sin(t * 1.6), him=him, man=man, fore=j, snow_=snow_, plaster=plaster)
    flakes(c, t + 2, .9, .22 + .7 * moving, .6, (1,))
def s_stop(c, t, u, d):
    """Gliding up in the floodlights. The rope stops. Then the lights go, one pair after the other, up the hill."""
    k = t - STOP; off = lambda i: 1.0 if t < OFF[i + 1] else (.65 if .05 < t - OFF[i + 1] < .085 else 0.0); dead = ramp(t, OFF[0], OFF[6]); st = k > 0; j = shake(t, STOP, 1.25, 1.9, 6.4); scare = t > OFF[4]
    with Cam(c, 1, 540, 960, shake(t, STOP, 26, 8, 52), shake(t, STOP, 34, 7, 44)):
        glide(c, t, u, 0.0 if st else 1.0, 1.0 + .10 * ease(u / d), 'night', off, dict(mood='happy' if not st else 'shock' if not scare else 'scared', look=(0, 0) if not st else (.4, -.9) if not scare else (-.3, .5)),
              dict(t=t, smile=1 if not st else 0, brow=-.2 if not st else 1, lid=.30 if not st else 0, wide=0 if not st else 1, look=(-.2, -.2) if not st else (.2, -.9) if not scare else (-.4, .9), talk=.0), dark=.40 * dead, j=j, sw=shake(t, STOP, .075, 1.7, 5.0), run=min(t, STOP))
        if 0 < k < .55: [line(c, [(540 + math.cos(a) * 84, 322 + math.sin(a) * 60), (540 + math.cos(a) * (84 + 150 * out_cubic(k * 5)), 322 + math.sin(a) * (60 + 110 * out_cubic(k * 5)))], 15, SUN_L, max(0, 1 - k * 2.4)) for a in (-2.9, -2.35, -.8, -.25, .25, 2.9)]
        if 0 < k < 1.1: R = random.Random(6); [(c.arc(x0 + 30 * dx * k, y0 + 1900 * k * k * sp + 60 * k, r_, 0, 2 * math.pi), fill_stroke(c, SNOW1, 6)) for x0, y0, dx, sp, r_ in ((R.uniform(180, 900), R.uniform(440, 520), R.uniform(-2, 2), R.uniform(.8, 1.5), R.uniform(6, 17)) for _ in range(12))]
    night_(c, .10 * dead); wash(c, (1, .95, .8), .30 * (1 - k / .10)) if 0 < k < .10 else None; vignette(c, .42 + .16 * dead)
def s_down(c, t, u, d):
    """Straight down between the skis."""
    k = ease(u / d); a = hook.at(10) - .04
    with Cam(c, lerp(1.34, 1.02, k), 520, 860, 0, 0, .05 * math.sin(t * 1.2)): blit(c, ground('night'), -210, -240)
    night_(c, .22); v = u / .85          # a clump of snow falls off a ski and gets small
    if v < 1: q = lerp(34, 3, v ** .6); soft(c, lerp(440, 500, v) + 30 * (1 - v), lerp(620, 800, v) + 40 * (1 - v), q * 1.6, q * 1.2, (.02, .04, .2), .5); c.arc(lerp(440, 500, v), lerp(560, 800, v ** .8), q, 0, 2 * math.pi); fill_stroke(c, SNOW1, max(2, q * .26))
    elif v < 1.7: [puff(c, 500 + 30 * (v - 1) * math.cos(i), 800 + 26 * (v - 1) * math.sin(i), 7 * (1.7 - v) + 2, (1, 1, 1), 1.7 - v) for i in range(7)]
    lap(c, t, 1.0, grab=1.0); snow(c, t, .10, .9, .7, (0,)); q = out_back((t - a) / .22, 1.8)
    if t > a:
        with Cam(c, max(.02, q), 790, 640, rot=.05): line(c, [(640, 720), (536, 792)], 13, PAPER, .9); box(c, 636, 556, 330, 168, 40, rgb('F0283C'), 17); text(c, '40 FEET', 801, 668, 86, PAPER)
    vignette(c, .55)
def s_last(c, t, u, d):
    """The whole mountain, and one chair that is not empty."""
    k = ease(u / d); z = lerp(1.15, 1.95, k)
    with Cam(c, z, 540, 1010, 0, lerp(-60, -190, k)):
        blit(c, mountain('night'), -110, 0); moon(c, 560, 985, 128); c.save(); c.translate(-110, 0); rope(c); [mini_chair(c, 78 + i * 118, t, 1.0, riders=(i == 5)) for i in range(11)]; c.restore()
    flakes(c, t, .8, .2, .5); vignette(c, .5)
def s_phone(c, t, u, d):
    """One percent. Then nothing but his own face."""
    a = call.at(10) - .05; dead = t > a; k = out_back(u / .26, 1.3)
    with Cam(c, 1.06 + .05 * u / d, 540, 860): blit(c, ground('night'), -210, -240)
    night_(c, .46); y = lerp(1500, 800, k)
    def scr(c):
        if not dead: rr(c, -150, -96, 270, 150, 30); c.set_source_rgb(*rgb('2B2F5C')); c.set_line_width(20); c.stroke(); rr(c, 132, -52, 26, 62, 9); fillc(c, '2B2F5C'); rr(c, -128, -74, 40, 106, 10); fillc(c, rgb('F0283C'), .55 + .45 * (math.sin(t * 16) > 0)); text(c, '1%', 0, 236, 190, rgb('F0283C'))
        else: c.set_source_rgb(*rgb('0A0C24')); c.paint(); head(c, 0, 60, 178, mood='sad' if t > a + .2 else 'shock', look=(0, .3), halo=False); c.rectangle(-300, -600, 600, 1200); fillc(c, '0A0C24', .52)
        c.new_path(); c.move_to(-276, -526); c.line_to(-60, -526); c.line_to(-276, -40); c.close_path(); fillc(c, (1, 1, 1), .07)
    phone(c, 540, y, .80, .04 * math.sin(t * 2) - .03, scr, .021 if dead else 1.0); frost(c, 540 - 252, y - 450, 504, 900, .34); two_hands(c, y + 540)
    wash(c, (1, .3, .3), .22 * (1 - (t - a) / .14)) if 0 < t - a < .14 else None; flakes(c, t, .7, .1, .6, (0,)); vignette(c, .55)
def s_nervous(c, t, u, d):
    """He will not look at you."""
    e = math.sin(t * 7.5); dart = 1 if e > .1 else -1 if e < -.5 else 0
    two(c, t, 1.42 + .10 * ease(u / d), 700, 640, him=dict(mood='calm', look=(1.3, -.2), tilt=.05), man=dict(look=(dart * .9, .25), brow=1, sweat=t * 1.3, wide=.25, blink=1 if .7 < u < .78 else 0, tilt=.03 * e)); vignette(c, .55)
def s_huh(c, t, u, d):
    """Keys? What keys."""
    h = ease(ramp(t, huh.at(3) - .05, huh.at(4) + .10)); kx, ky = lerp(1.0, 1.9, h), lerp(2.35, 3.9, h); a = .5 * math.sin(t * 15) * (1 - h)
    two(c, t, 1.16 + .05 * u / d, 640, 700, him=dict(mood='calm', look=(1.3, .45 if h < .5 else -.1), tilt=.04), man=dict(look=(-.2, 1.0) if h < .3 else (-1.0, -.1), brow=1, wide=.4 * h, talk=talk_amt(huh, t), sweat=t * 1.2, front=(True, True)), mhands=((-.24, 3.60), (kx, ky)), over=lambda c: keys(c, GX0 + 122 * kx + 6, GY0 + 122 * ky + 46, 74, a) if h < .9 else None); vignette(c, .52)
def s_title(c, t, u, d):
    """Two specks in front of the moon."""
    k = ease(u / d)
    with Cam(c, 1.42 + .10 * k, 540, 1030, 0, 60):
        blit(c, mountain('night'), -110, 0); moon(c, 556, 975, 150); c.save(); c.translate(-110, 0); rope(c); [mini_chair(c, 78 + i * 118, t, 1.0, riders=(i == 5), sw=.10 * math.sin(t * 2.2) if i == 5 else 0) for i in range(11)]; c.restore()
    flakes(c, t, .8, .25, .55)
    with Cam(c, .94, CX, 640): title_words(c, u, 640)
    vignette(c, .5)

# ---------------- how to get down ----------------
def s_four(c, t, u, d):
    """A house of four floors next to the chair."""
    blit(c, hill('night'), -110, 140); night_(c, .30); gy, fh = 1240, 128; a = q1.at(3) - .04
    c.save(); c.rectangle(-20, gy - 6, W + 40, H); lgrad(c, 0, gy, 0, H, ((0, 'A7BBF2'), (1, '3A4FA6'))); c.fill(); c.restore(); line(c, [(-20, gy - 4), (W + 20, gy - 4)], 14, INK, .6)
    with Cam(c, punch(u, .04) + .05 * u / d, 540, 900):
        for i in range(4):
            on = t > a + .085 * i; q = out_back((t - a - .085 * i) / .2, 1.6) if on else 0; y1 = gy - fh * i; box(c, 610, y1 - fh, 350, fh, 6, mix(rgb('5A4A7E'), rgb('B4686A'), .8 if on else .35), 15)
            for wx in (640, 850): box(c, wx, y1 - fh + 28, 78, 66, 6, mix(rgb('2A3266'), rgb('FFD98A'), 1 if on else 0), 10); (glow(c, wx + 39, y1 - fh + 60, 110, SUN, .4) if on else None)
            if on: text(c, str(i + 1), 785, y1 - 26, 100 * max(.02, q), PAPER, stroke=12)
        poly(c, [(580, gy - 4 * fh), (785, gy - 4 * fh - 110), (990, gy - 4 * fh)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, SNOW1, 15)
        ride(c, 300, 596, .33, t, .03 * math.sin(t * 1.5), him=dict(mood='scared', look=(.2, 1.4)), man=dict(look=(.2, 1), brow=1, t=t)); line(c, [(-60, 238 + 8 * math.sin(t)), (300, 240), (660, 236)], 11, INK); k = ease(ramp(t, q1.at(2), q1.at(4) + .1)); y1 = lerp(740, gy - 26, k)
        [line(c, [(300, yy), (300, min(yy + 26, y1))], 14, SUN) for yy in range(740, int(y1), 48)]; poly(c, [(300, y1 + 20), (268, y1 - 30), (332, y1 - 30)]); fill_stroke(c, SUN, 11)
    flakes(c, t, .8, .15, .5); vignette(c, .5)
def ic_jump(c, x, y, s): c.rectangle(x - s, y + s * .55, 2 * s, s); fillc(c, SNOW1); sticker(c, (x - s, y - s * 1.2, x + s, y + s), lambda c: hero(c, x, y + s * .42, s * 1.45, feet=((-.20, -.10), (.20, -.14)), hands=((-.26, -.10), (.26, -.10)), pack=False, mood='shock', lean=.10), rim=(1, 1, 1), w=2, a=.7); [line(c, [(x + dx * s, y - s * .9), (x + dx * s, y - s * .5)], s * .09, PAPER) for dx in (-.62, .66)]
def ic_climb(c, x, y, s): line(c, [(x - s * 1.1, y - s * .42), (x + s * 1.1, y - s * .62)], s * .13, INK); hero(c, x, y + s * .98, s * 1.32, feet=((-.14, -.16), (.12, -.04)), hands=((-.13, -.50), (.13, -.53)), pack=False, mood='scared', look=(0, 1))
def ic_sit(c, x, y, s): box(c, x - s * .62, y - s * .30, s * 1.24, s * .62, s * .12, RED, s * .10); hero(c, x, y + s * .92, s * 1.42, crouch=.62, feet=((-.12, .0), (.12, .0)), hands=((-.17, .17), (.17, .17)), pack=False, mood='calm'); line(c, [(x - s * .8, y + s * .30), (x + s * .8, y + s * .30)], s * .12, INK)
ROWS = ((560, ('JUMP',), ic_jump, 1, 104), (800, ('CLIMB', 'THE CABLE'), ic_climb, -1, 80), (1040, ('SIT STILL',), ic_sit, 1, 104))
def signpost(c, t, verdict=None, behind=None):
    back(c, t, 'night', None, 1.0, 40); night_(c, .42); flakes(c, t, .7, .15, .5, (0,)); post(c, 540, 424, 1620); TA = (q1.at(6) - .06, q1.at(7) - .06, q1.at(11) - .10)
    for i, (y, lab, ic, dr, sz) in enumerate(ROWS):
        k = out_back((t - TA[i]) / .34, 1.5) if t > TA[i] else 0; v = 0 if verdict is None else t - verdict; fl = max(0, v - .06 - .05 * i) * 2.1
        if i < 2: board(c, 540, y, 800, 196, lab, ic, k, dr, fall=fl, bad=ramp(v, 0, .10), size=sz)
        else:
            if behind: behind(c)
            with Cam(c, 1 + .09 * out_back(v / .26, 2.2) if v > 0 else 1, 540, y): board(c, 540, y, 800, 196, lab, ic, k, dr, good=ramp(v, 0, .12), size=sz)
        if v > 0 and i < 2 and fl < .5: cross_(c, 540 + dr * 60, y + 900 * fl ** 2, 92, v)
def s_pick(c, t, u, d):
    """Three ways down."""
    signpost(c, t); t0, t1 = q1.t1 + .04, a1.t0; yy = 366
    if t0 <= t < t1:
        q = (t - t0) / (t1 - t0); n = max(1, 3 - int(q * 3)); fr = (q * 3) % 1
        with Cam(c, 1 + .18 * (1 - ease(fr * 2.5)), CX, yy): c.arc(CX, yy, 74, 0, 2 * math.pi); fill_stroke(c, INK, 6, PAPER); c.set_line_width(14); c.set_source_rgb(*SUN); c.arc(CX, yy, 62, -math.pi / 2, -math.pi / 2 + 2 * math.pi * max(.001, 1 - q)); c.stroke(); text(c, str(n), CX, yy + 30, 88, PAPER)
    vignette(c, .5)
def s_answer(c, t, u, d):
    """He knows this one."""
    q = out_back(ramp(u, .02, .30), 1.3); signpost(c, t, a1.t0 + .02, lambda c: gus(c, lerp(1320, 800, q), 700, 150, t, hands=((-1.75, 1.35), (1.0, 3.4)), bends=(-1, -1), floor=3.3, look=(-.7, .5), talk=talk_amt(a1, t), brow=-.3, lid=.25, tilt=.05, keys_=False)); tick_(c, 926, 962, 62, t - a1.t0 - .10); wash(c, (.2, 1, .6), .16 * (1 - u / .16)) if u < .16 else None; vignette(c, .45)
def s_liberty(c, t, u, d):
    """New York, New York."""
    a, b = a1.at(6) - .06, a1.at(8) - .08; z = 1.0 + .04 * u / d; k = ease(ramp(t, b, b + .22)); q = out_back((t - a) / .26, 1.7) if t > a else 0
    with Cam(c, z + .52 * k, lerp(540, 690, k), lerp(900, 780, k)): skyline(c, t); liberty(c, 540, 1200, .82, t, rule=q)
    snow(c, t, .16, .55, .8, (0, 1)); vignette(c, .42)

# ---------------- eleven ----------------
def s_fingers(c, t, u, d):
    """The cold comes in from the tips. A poke: nothing."""
    k = ease(ramp(t, cold.at(1), cold.at(5) + .1)); a = cold.at(8) - .06; p = max(0, math.sin((t - a) * 13)) if a < t < cold.at(10) + .3 else 0
    with Cam(c, 1.10, 540, 860): blit(c, ground('night'), -210, -240)
    night_(c, .48)
    with Cam(c, punch(u, .05) + .07 * u / d, 540, 900):
        glow(c, 520, 720, 560, rgb('7FC4FF'), .34 * k); bare_hand(c, 520, 1020, 330, k, t, rot=-.04 + .02 * math.sin(t * 11) + .02 * p)
        if t > a - .25: q = out_cubic((t - a + .25) / .25); c.save(); c.translate(lerp(1250, 842 - 66 * p, q), 640 + 10 * p); c.rotate(-1.45); rr(c, -92, 150, 184, 900, 56); fill_stroke(c, TEAL, 20); rr(c, -80, 96, 160, 76, 34); fill_stroke(c, PAPER, 17); c.save(); c.scale(.84, 1); c.arc(0, 0, 118, 0, 2 * math.pi); c.restore(); fill_stroke(c, EMBER, 20); rr(c, -34, -168, 68, 128, 33); fill_stroke(c, EMBER, 18); c.restore()
        if t > cold.at(9): q = out_back((t - cold.at(9)) / .24, 2); text(c, '?', 250, 520, 210 * max(.02, q), SUN, stroke=20)
    flakes(c, t, .8, .12, .6); vignette(c, .58)
def rubs(c, t, y=0):
    """His mittens going back and forth."""
    a = 26 * math.sin(t * 34); x0, y0 = HX0 + 6, HY0 + 126 * 2.02; arm3(c, (HX0 - 103, HY0 + 222), (HX0 - 168, y0 + 70), (x0 - 20, y0 + a), 126); arm3(c, (HX0 + 103, HY0 + 222), (HX0 + 176, y0 + 70), (x0 + 28, y0 - a), 126); [line(c, [(x0 + sd * (92 + 16 * i), y0 - 60 + 44 * i), (x0 + sd * (136 + 18 * i), y0 - 76 + 50 * i)], 12, PAPER, .8) for sd in (-1, 1) for i in (0, 1, 2)]
HIDE = dict(front=(False, False))
def s_rub(c, t, u, d):
    """Rubbing. Until somebody says no."""
    a = pits.at(1) - .05; no = t > a; g = ease(ramp(t, pits.t0 - .05, a + .05)); x0, y0 = HX0 + 6, HY0 + 254
    def ex(c):
        if not no: rubs(c, t)
        else: rubs(c, a)
        arm3(c, (GX0 - 112, GY0 + 238), (GX0 - 170, GY0 + 330), (lerp(GX0 - 60, GX0 - 196, g), lerp(GY0 + 430, GY0 + 268, g)), 122, PARKA, rgb('7A4A32')) if g > .02 else None
    two(c, t, 1.20 + .05 * u / d, 480, 700, snow_=.18, him=dict(mood='cold' if not no else 'shock', shiver=.8 * (not no), look=(.2, .8) if not no else (1.2, -.2), blink=0, **HIDE), hands=((-.3, 3.0), (.3, 3.0)), man=dict(look=(-1, .3) if g > .1 else (0, .2), brow=-.4 if g > .1 else .5, talk=talk_amt(pits, t), front=(False, True)), mhands=((-.24, 3.60), (1.02, 3.60)), extra=ex, over=lambda c: cross_(c, x0 + 6, y0, 118, t - a))
    wash(c, (1, .2, .2), .24 * (1 - (t - a) / .16)) if 0 < t - a < .16 else None; vignette(c, .52)
def s_pits(c, t, u, d):
    """Not those armpits."""
    t1, t2 = pits.at(2) + .10, pits.at(3) - .04; r1 = ease(ramp(t, t1, t1 + .34)) * (1 - ease(ramp(t, t2 + .10, t2 + .34))); own = ease(ramp(t, t2 + .20, t2 + .52)); lift = r1
    def ex(c):
        s1, s2 = (HX0 - 103, HY0 + 222), (HX0 + 103, HY0 + 222); hx, hy = GX0 - 94, GY0 + 304
        if own < .5: arm3(c, s1, (HX0 - 170, HY0 + 330), (HX0 - 30, HY0 + 330), 126)
        else: arm3(c, s1, (HX0 - 150, HY0 + 372), (HX0 + 78, HY0 + 292), 126)
        if r1 > .02 or own < .5: arm3(c, s2, (lerp(HX0 + 176, HX0 + 190, r1), lerp(HY0 + 330, HY0 + 322, r1)), (lerp(HX0 + 60, hx, r1), lerp(HY0 + 330, hy, r1)), 126)
        else: arm3(c, s2, (HX0 + 152, HY0 + 380), (HX0 - 80, HY0 + 300), 126)
        line(c, [(GX0 - 112, GY0 + 240), (GX0 - 184 - 40 * lift, GY0 + lerp(336, 210, lift)), (GX0 - lerp(26, 150, lift), GY0 + lerp(440, 60, lift))], 74, INK); line(c, [(GX0 - 112, GY0 + 240), (GX0 - 184 - 40 * lift, GY0 + lerp(336, 210, lift)), (GX0 - lerp(26, 150, lift), GY0 + lerp(440, 60, lift))], 50, PARKA); c.arc(GX0 - lerp(26, 150, lift), GY0 + lerp(440, 60, lift), 36, 0, 2 * math.pi); fill_stroke(c, rgb('7A4A32'), 13)
    two(c, t, 1.22 + .05 * u / d, 540, 700, snow_=.18, him=dict(mood='happy' if own > .8 or r1 > .6 else 'calm' if t < t2 else 'shock', look=(1.3, .3), tilt=.08 * r1, **HIDE), hands=((-.3, 3.0), (.3, 3.0)), man=dict(look=(-1.1, .5) if t < t1 + .2 else (-1.2, .2), brow=-.9 if r1 > .4 or t > t2 else .3, lid=.42 if r1 > .4 or t > t2 else 0, talk=talk_amt(pits, t), front=(False, True)), mhands=((-.24, 3.60), (1.02, 3.60)), extra=ex); vignette(c, .5)

# ---------------- the next rule ----------------
def s_awkward(c, t, u, d):
    """They look at each other. They look away."""
    a, b = hug.at(2) - .02, hug.at(3) + .28; g = a < t < b; w = t >= b
    two(c, t, 1.10 + .03 * u / d, 540, 700, snow_=.26, him=dict(mood='calm' if not w else 'smug', look=(1.4, -.2) if g else (-1.3, -.6) if w else (0, .1), tilt=.06 if g else -.05 if w else 0, blink=1 if a - .10 < t < a else 0), man=dict(look=(-1.2, .3) if g else (1.2, -.7) if w else (0, .1), brow=.5 if g else .1, blink=1 if a - .12 < t < a - .02 else 0, wide=.3 if g else 0)); vignette(c, .5)
def s_penguins(c, t, u, d):
    """This is how the professionals do it."""
    a = hug.at(9) - .06; q = out_back((t - a) / .26, 1.4) if t > a else 0; sp = lerp(1.24, .98, q); X = lambda x: 548 + (x - 548) * sp
    with Cam(c, 1.0 + .06 * ease(u / d) + .10 * min(1, q), 548, 900):
        blit(c, hill('night'), -110, -60); night_(c, .20)
        for j in range(4):
            for i in range(-1, 9):
                if j == 2 and i in (3, 4): continue
                penguin(c, X(-40 + i * 168 + (j % 2) * 84), 890 + j * 170, 400, t, math.sin(t * .9 + i + j) if j != 2 or i not in (2, 5) else (1 if i == 2 else -1), (i + 1) * 5 + j)
            if j == 2: c.save(); c.rectangle(-400, 0, 2000, 1235); c.clip(); gus(c, X(646), 868 - 12 * min(1, q), 96, t, look=(-.9, .2) if q < .5 else (.9, -.5), brow=.6, wide=.4 * min(1, q), plaster=1, keys_=False, snow_=.2); bust(c, X(456), 912, 100, t, mood='calm' if q < .5 else 'happy', look=(1, -.1), halo=False); heap(c, X(456), 912 - 112, 128, 26, 2, lw=11); c.restore()
    snow(c, t, .9, .8, .9, (0, 1)); vignette(c, .45)
def hugged(c, x, y, s, t, snow_=0.0, him=None, man=None, sw=0.0, legs=True, kick=(0, 0, 0, 0)):
    """The two of them holding on to each other."""
    dx, gx_ = 62, -58; hx, gx = HX0 + dx, GX0 + gx_; r = HR; br = rgb('7A4A32')
    def ex(c):
        arm3(c, (hx - 104, HY0 + 250), (hx - 120, HY0 + 372), (hx + 86, HY0 + 346), r); arm3(c, (gx + 112, GY0 + 240), (gx + 172, GY0 + 410), (gx - 60, GY0 + 392), 122, PARKA, br); arm3(c, (hx + 96, HY0 + 250), (hx + 178, HY0 + 342), (gx + 84, HY0 + 266), r)
        c.arc(hx - 134, HY0 + 276, 40, 0, 2 * math.pi); fill_stroke(c, br, 14); [line(c, [(hx - 152 + 16 * i, HY0 + 256), (hx - 150 + 16 * i, HY0 + 276)], 7, mix(br, INK, .5)) for i in range(3)]
    ride(c, x, y, s, t, sw, him=dict(front=(False, False), **(him or {})), man=dict(front=(False, False), t=t, **(man or {})), hands=((-.3, 3.0), (.3, 3.0)), mhands=((-.3, 3.3), (.3, 3.3)), extra=ex, hx=dx, gx=gx_, hy=34, gy=-14, snow_=snow_, legs=legs, kick=kick)
def s_hug(c, t, u, d):
    """Tight. Nobody knows where to look."""
    a = hug.at(12) - .05; q = out_back(ramp(t, a - .10, a + .16), 1.4); sq = .10 * math.exp(-((t - a) * 5)) * math.cos((t - a) * 22) if t > a else 0
    with Cam(c, 1.06, 540, 700): back(c, t, 'night', None, 1.1, 30)
    night_(c, .18); flakes(c, t, .7, .18, .5, (0,)); e = .5 + .5 * math.sin(t * 2.2)
    with Cam(c, 1.22 + .07 * u / d, 540, 720):
        if t < a - .06: ride(c, 540, 1180, 1, t, 0, him=dict(mood='smug', look=(1.2, 0), tilt=.10 * ramp(u, 0, .3)), man=dict(look=(-1.1, .4), brow=.4, t=t, tilt=-.08 * ramp(u, 0, .3)), snow_=.28, hx=40 * ramp(u, 0, .3), gx=-30 * ramp(u, 0, .3), hands=((-.8, 2.5), (1.5, 2.2)), mhands=((-1.5, 2.6), (1.0, 3.0)))
        else: hugged(c, 540, 1180, 1.0, t, .28, dict(mood='smug' if t < hug.at(14) else 'calm', look=(-1.4, -.4 - .4 * e), tilt=.20 + sq), dict(look=(1.2, -.5 - .3 * e), brow=.2, wide=.3, tilt=-.06 - sq))
    flakes(c, t + 3, .8, .2, .6, (1,)); vignette(c, .5)
def s_hours(c, t, u, d):
    """The moon goes over. The snow does not stop."""
    v = ease(clamp(u / (d - .10))); a = lerp(-2.7, -.45, v); blit(c, hill('night'), -110, 60)
    for i in range(44): r_ = 260 + (i * 97) % 700; b = (i * 2.39) % 6.28; y_ = 760 + r_ * math.sin(b + v * .7); (c.new_path(), c.arc(540, 760, r_, b + v * .7, b + v * .7 + .16), c.set_source_rgba(1, 1, 1, .34 * (y_ < 560)), c.set_line_width(3.2), c.stroke())
    moon(c, 540 + 520 * math.cos(a), 720 + 430 * math.sin(a), 66); c.save(); c.rectangle(-200, 648, 1500, 1400); c.clip(); blit(c, hill('night'), -110, 60); c.restore(); night_(c, .18); snow(c, t * 3.2, .3, 1.5, .8, (0,))
    with Cam(c, 1.0 + .03 * v, 540, 800): hugged(c, 540, 1262, .80, t, .22 + .85 * v, dict(mood='tired' if v > .45 else 'smug', look=(-.6, 0), tilt=.20), dict(look=(.8, -.2), brow=.2, lid=.20 + .40 * v, tilt=-.06, ice=v), kick=(0, 0, 0, 0))
    snow(c, t * 3.2 + 2, .4, 1.8, .9, (1, 2)); vignette(c, .5)
def s_kick(c, t, u, d):
    """Four feet, one beat."""
    p = t * 11; K = [max(0, math.sin(p + ph)) for ph in (0, math.pi, math.pi * .5, math.pi * 1.5)]; b = abs(math.sin(p))
    with Cam(c, 1.05, 540, 1000): back(c, t, 'night', None, 1.1, 30)
    night_(c, .16); flakes(c, t, .7, .15, .5, (0,))
    with Cam(c, 1.0 + .04 * u / d, 540, 800, 0, 5 * b): ride(c, 540, 930, .78, t, .03 * math.sin(p), him=dict(mood='happy', tilt=.05 * math.sin(p)), man=dict(look=(-.3, .6), brow=.1, smile=1, t=t, ice=.6, tilt=-.05 * math.sin(p)), snow_=.42, kick=K)
    flakes(c, t + 3, .8, .2, .6, (1,)); vignette(c, .45)
def s_sing(c, t, u, d):
    """Badly, but together."""
    p = t * 9; m = .35 + .6 * abs(math.sin(p))
    def notes(c): [note(c, (-1 if i % 2 else 1) * (30 + 330 * v) + 22 * math.sin(v * 9 + i), -470 - 560 * v, 92 + 40 * v, (SUN, rgb('8DF59A'), rgb('FF9AB8'))[i % 3], .3 * math.sin(v * 8 + i), i % 3 == 0) for i in range(7) for v in ((t * .8 + i / 7) % 1,) if .04 < v < .97]
    two(c, t, 1.24 + .06 * u / d, 540, 660, snow_=.46, him=dict(mood='happy', talk=m, tilt=.12 * math.sin(p * .5), look=(.4, -.4)), man=dict(look=(-.4, -.6), brow=.6, talk=m, ice=.7, blink=1, tilt=.12 * math.sin(p * .5)), back=notes); vignette(c, .45)
def s_awake(c, t, u, d):
    """Nobody."""
    a = sing.at(8) - .02; hit = t > a; q = ease(ramp(u, .05, .55)); y = lerp(-1900, GY0 - 190, ramp(t, a - .26, a))
    def ov(c):
        if not hit and t > a - .26: c.arc(GX0 + 10, y, 74, 0, 2 * math.pi); fill_stroke(c, SNOW1, 15)
        if hit: k = t - a; [(c.arc(GX0 + 10 + math.cos(an) * 520 * k, GY0 - 170 + math.sin(an) * 420 * k + 900 * k * k, 30 * max(0, 1 - k * 1.5) + 4, 0, 2 * math.pi), fill_stroke(c, SNOW1, 9)) for an in (-2.8, -2.3, -1.8, -1.2, -.7, -.3)] if k < .6 else None
    two(c, t, 1.30, 610, 650, snow_=.5, him=dict(mood='happy' if hit else 'calm', look=(1.3, -.2)), man=dict(look=(0, .4) if not hit else (0, 0), brow=.2 if not hit else 1, lid=.95 * q if not hit else 0, wide=1 if hit else 0, tilt=.26 * q * (0 if hit else 1), ice=.8, snow_=.5), over=ov, gy=0); vignette(c, .5)

# ---------------- three ----------------
def s_ask(c, t, u, d):
    """Three in the morning, from behind: every chair in front of them is empty."""
    k = ease(ramp(t, ask.at(3) - .12, ask.at(4) + .15))
    with Cam(c, 1.10 + .10 * ease(u / d), 540, 560): blit(c, uphill('night'), -110, 0); ahead(c, t)
    night_(c, .16); snow(c, t, .5, .6, .7, (0,))
    with Cam(c, 1.0 + .09 * ease(u / d), 540, 760): ride_back(c, 540, 1190, 1.0, t, .016 * math.sin(t * 1.25), .62, lerp(.02 * math.sin(t * 58), -.22, k), .03 * math.sin(t * 2), 34 * k); puffs(c, 690, 560, 90, t, 1.5, .5); puffs(c, 420, 500, 80, t + .7, 1.9, .4)
    snow(c, t + 3, .6, .7, .9, (1,)); vignette(c, .55)
def s_check(c, t, u, d):
    """Somebody with a torch: this one is empty, this one is empty."""
    a = ask.at(8) - .05; z = 1.75; CHX = [160 + i * 118 for i in range(5)]
    with Cam(c, z + .06 * u / d, 480, 960, 100, -330):
        blit(c, mountain('night'), -110, 0); night_(c, .22); c.save(); c.translate(-110, 0); i = min(4, max(0, int((t - a) / .24 + 1))) if t > a else 0; tx, ty = CHX[i], cable_y(CHX[i]) + 60; fx, fy = 505, slope_y(505) + 34
        c.new_path(); c.move_to(fx + 26, fy - 62); an = math.atan2(ty - fy + 62, tx - fx - 26); R_ = math.hypot(ty - fy + 62, tx - fx - 26) + 60; c.line_to(fx + 26 + math.cos(an - .13) * R_, fy - 62 + math.sin(an - .13) * R_); c.line_to(fx + 26 + math.cos(an + .13) * R_, fy - 62 + math.sin(an + .13) * R_); c.close_path(); g = cairo.RadialGradient(fx + 26, fy - 62, 0, fx + 26, fy - 62, R_); g.add_color_stop_rgba(0, 1, .95, .7, .75); g.add_color_stop_rgba(1, 1, .95, .7, .12); c.set_source(g); c.fill()
        rope(c); [mini_chair(c, x, t, 1.0, riders=(j == 4)) for j, x in enumerate(CHX)]; [mini_chair(c, x, t) for x in (42, 750, 868)]
        for j, x in enumerate(CHX[:4]): tick_(c, x + 2, cable_y(x) - 40, 19, t - a - .24 * j + .05) if t > a + .24 * j - .05 else None
        if t > a + .24 * 3 + .12: q = out_back((t - a - .84) / .24, 2); text(c, '?', CHX[4], cable_y(CHX[4]) - 22, 92 * max(.02, q), SUN, stroke=10)
        # nobody in particular
        c.save(); c.translate(fx, fy); line(c, [(-10, -30), (-12, 0)], 13, INK); line(c, [(8, -30), (10, 0)], 13, INK); rr(c, -20, -84, 40, 60, 15); fill_stroke(c, rgb('55608F'), 6); c.arc(0, -100, 21, 0, 2 * math.pi); fill_stroke(c, rgb('8E97C4'), 6); text(c, '?', 0, -89, 32, PAPER); line(c, [(8, -66), (28, -62)], 12, INK); rr(c, 20, -70, 26, 14, 4); fill_stroke(c, SUN, 5); c.restore(); c.restore()
    flakes(c, t, .8, .3, .5, (0,)); vignette(c, .5)
def s_guilty(c, t, u, d):
    """The snow on his chest starts to slip. He puts it back."""
    a = ask.at(13); sl = .62 * ease(ramp(u, .10, .55)) * (1 - ease(ramp(t, a, a + .22))); p = ease(ramp(t, a - .22, a)) * (1 - ease(ramp(t, a + .52, a + .75))); pat = 9 * math.sin(t * 30) * (a < t < a + .5); e = math.sin(t * 9)
    two(c, t, 1.52 + .05 * u / d, 740, 700, snow_=.72, ice=1.0, dark=.24, him=dict(mood='calm', look=(1.5, .1), tilt=.06), man=dict(look=(.9 if e > 0 else -.9, .6 if sl > .1 else 0), brow=1, wide=.5, sweat=t * 1.6, front=(True, True)), mhands=((-.24, 3.60), (lerp(1.02, .66, p), lerp(3.60, 2.55, p) + pat / 122)), slid=sl); vignette(c, .56)
def s_slip(c, t, u, d):
    """I do. I mean, they do."""
    b = slip.at(2) - .06; q = ease(ramp(t, slip.t0 + .62, b)); oops = slip.at(1) + .34 < t < b; z = 1.62 if t < b else 1.36; wh = t > slip.at(6) - .05
    two(c, t, z + .05 * u / d, 750 if t < b else 660, 640, snow_=.72, ice=1.0, dark=.24, him=dict(mood='calm', look=(1.6, 0), tilt=lerp(.0, .16, q)), hx=70 * q, man=dict(look=(-.1, 0) if t < slip.at(1) + .3 else (0, .1) if oops else (1.2, -.9) if wh else (-1.0, .1), brow=-.3 if t < slip.at(1) + .3 else 1, wide=1 if oops else .2, talk=talk_amt(slip, t), sweat=t * 1.4 if t > slip.at(1) + .3 else 0, tilt=.04 * math.sin(t * 6) * (t < slip.at(1) + .3))); vignette(c, .56)

# ---------------- morning ----------------
def rays(c, x, y, t, a, n=16, r1=1900):
    for i in range(n): q = i * 2 * math.pi / n + t * .05; poly(c, [(x, y), (x + r1 * math.cos(q), y + r1 * math.sin(q)), (x + r1 * math.cos(q + .17), y + r1 * math.sin(q + .17))]); fillc(c, SUN_L, a)
def s_sunup(c, t, u, d):
    k = out_cubic(u / d * 1.15); q = ease((u + .1) / .5); sy = lerp(1010, 720, k)
    with Cam(c, 1.42 + .10 * k, 540, 1000, 0, 30):
        blit(c, mountain('night'), -110, 0); blit(c, mountain('dawn'), -110, 0, q); c.save(); c.new_path(); c.move_to(-200, -200); c.line_to(1400, -200); c.line_to(1400, slope_y(1510)); [c.line_to(x - 110, slope_y(x)) for x in range(1400, -100, -20)]; c.line_to(-200, 1700); c.close_path(); c.clip(); glow(c, 380, sy, 720, SUN_L, .9 * k); rays(c, 380, sy, t, .13 * k); c.arc(380, sy, 92, 0, 2 * math.pi); fillc(c, 'FFF6D8', q); c.restore()
        c.save(); c.translate(-110, 0); rope(c); [mini_chair(c, 78 + i * 118, t, 1.0, riders=(i == 5)) for i in range(11)]; c.restore()
    vignette(c, .28)
def dawn2(c, t, z, fx, fy, him, man, snow_=.3, plaster=1.0, slid=0.0, sw=0.0, **k):
    """Both of them in the morning light."""
    with Cam(c, 1 + (z - 1) * .45, fx, fy): blit(c, hill('dawn'), -110, 30); glow(c, 860, 560, 620, SUN_L, .8); rays(c, 860, 560, t, .09); c.arc(860, 560, 76, 0, 2 * math.pi); fillc(c, 'FFF6D8'); c.save(); c.rectangle(-200, 632, 1500, 1500); c.clip(); blit(c, hill('dawn'), -110, 30); c.restore(); base(c, 540, 652, 150, 0, 'dawn')
    m = dict(t=t, sun=1.0); m.update(man)
    with Cam(c, z, fx, fy): ride(c, 540, 1180, 1.0, t, .010 * math.sin(t * 1.3) + sw, him=him, man=m, snow_=snow_, plaster=plaster, slid=slid, **k)
def s_made(c, t, u, d):
    """Both arms up."""
    q = out_back(ramp(u, .0, .26), 1.6); dawn2(c, t, 1.06 + .05 * u / d, 540, 720, dict(mood='happy', tilt=.05 * math.sin(t * 9)), dict(smile=1, brow=-.1, look=(-.5, -.3), blink=1, ice=.5), snow_=lerp(.72, .22, q), hands=((-1.35, lerp(2.6, -.55, q)), (1.30, lerp(2.6, -.75, q))), sw=.03 * math.sin(u * 14) * (1 - u))
    R = random.Random(4); [(c.arc(330 + math.cos(an) * v * (u + .18), 430 + math.sin(an) * v * (u + .18) + 900 * u * u, max(1, rr_ * (1 - u * .6)), 0, 2 * math.pi), fill_stroke(c, SNOW1, min(8, max(1, rr_ * .3)))) for an, v, rr_ in ((R.uniform(-3.0, -.2), R.uniform(300, 900), R.uniform(9, 30)) for _ in range(16))] if u < .9 else None; vignette(c, .28)
def s_slide(c, t, u, d):
    """The snow lets go."""
    a, b = sun.at(10), sun.at(14) + .10; v = ramp(t, a, b); sl = 2.6 * v ** 2.4 + .05 * math.sin(t * 30) * (0 < v < .5); lk = t > sun.at(13)
    dawn2(c, t, 1.62 + .10 * ease(u / d), 770, 800, dict(mood='calm' if not lk else 'shock', look=(1.4, .7)), dict(look=(-.3, -.2) if not lk else (-.4, 1.3), brow=.1 if not lk else 1, wide=0 if not lk else .7, smile=1 if not lk else 0, ice=.35), snow_=.22, plaster=1.0, slid=sl, mhands=((-.24, 3.60), (1.55, 3.3))); vignette(c, .34)
def s_patch(c, t, u, d):
    """Two words."""
    z = 1 + .55 * (1 - out_cubic(u / .22)); c.set_source_rgb(*PARKA); c.paint(); lgrad(c, 0, 0, 0, H, ((0, 'F6C25A'), (1, 'C98A2A'))); c.paint(); [line(c, [(-20, 120 + 300 * i), (W + 20, 150 + 300 * i)], 16, PARKA_D, .7) for i in range(7)]; line(c, [(90, -20), (90, H + 20)], 60, INK); line(c, [(90, -20), (90, H + 20)], 26, STEEL)
    with Cam(c, z + .05 * u / d, 560, 780, shake(t, jack.t0, 16), shake(t, jack.t0, 12, 7, 39), -.03):
        rr(c, 560 - 420, 780 - 236, 860, 520, 60); fillc(c, (0, 0, 0), .22); patch(c, 560, 780, 800); [line(c, [(560 - 366 + 46 * i, 780 - 214), (560 - 342 + 46 * i, 780 - 214)], 8, RED_D, .9) for i in range(17)]; [line(c, [(560 - 366 + 46 * i, 780 + 214), (560 - 342 + 46 * i, 780 + 214)], 8, RED_D, .9) for i in range(17)]
        for x, y, w, h, sd in ((230, 1040, 260, 90, 3), (830, 1060, 300, 110, 5), (520, 1076, 200, 70, 6)): heap(c, x, y + 160 * ease(u / d), w, h, sd, lw=15)
    v = ramp(u, 0, .5); [puff(c, 560 + math.cos(i * .7) * (300 + 420 * v), 800 + math.sin(i * .7) * (200 + 320 * v), 26 * (1 - v), (1, 1, 1), 1 - v) for i in range(9)]; vignette(c, .38, (.10, .04, .02))
def s_sorry(c, t, u, d):
    """Caught."""
    dawn2(c, t, 1.48 + .05 * u / d, 740, 640, dict(mood='calm', look=(1.5, 0), tilt=.05), dict(look=(-.7, .7) if (t * .9) % 1 < .6 else (.5, .8), brow=1, talk=talk_amt(ride_, t), tilt=.10, blink=1 if .6 < u < .7 else 0), snow_=.14, plaster=0.0, mhands=((-.24, 3.60), (1.55, 3.3))); vignette(c, .34)
def hut_inside(c, lev=0.0):
    """What you see through the window from outside."""
    lever(c, -285, -560, 118, lev)
def s_note(c, t, u, d):
    """Back in five minutes."""
    k = ease(ramp(t, ride_.at(4) - .02, ride_.at(6) + .1)); z = lerp(1.0, 1.75, k)
    with Cam(c, z, lerp(540, 744, k), lerp(900, 850, k)):
        with Cam(c, 1.5, 540, 640): blit(c, hill('dawn'), -110, 60)
        glow(c, 150, 620, 640, SUN_L, .55); lgrad(c, 0, 1200, 0, H, ((0, 'FFF1DF'), (1, 'C9A2CC'))); c.rectangle(-200, 1212, 1500, 900); c.fill(); line(c, [(-200, 1212), (1300, 1212)], 13, INK, .5); hut_out(c, 540, 1236, 760, t, .0, 1.0, 'dawn', hut_inside); [heap(c, x, 1262, w, h, i, lw=13) for i, (x, w, h) in enumerate(((160, 330, 70), (930, 360, 84)))]
    vignette(c, .30)
def s_keys(c, t, u, d):
    """The one ring with the one key."""
    a = turns.at(6) - .05; sw = .16 * math.sin(t * 6.5); q = out_back(u / .26, 1.3); vgrad(c, [(0, 'FF9168'), (.6, 'FFDF9E'), (1, 'FFF1DF')]); rays(c, 540, 560, t, .22)
    with Cam(c, punch(u, .04) + .05 * u / d, 540, 760):
        c.save(); c.translate(540, lerp(-200, 470, q)); c.save(); c.rotate(.10); rr(c, -112, -900, 224, 830, 60); fill_stroke(c, PARKA, 22); rr(c, -100, -140, 200, 88, 38); fill_stroke(c, PAPER, 19); c.save(); c.scale(.84, 1); c.arc(0, 0, 138, 0, 2 * math.pi); c.restore(); fill_stroke(c, rgb('7A4A32'), 22); c.restore(); keys(c, 0, 176, 420, sw); c.arc(0, 60, 52, 0, 2 * math.pi); fill_stroke(c, rgb('7A4A32'), 18); c.restore()
        if t > a: z = out_back((t - a) / .24, 1.8); c.save(); c.translate(812, 806); c.rotate(.10); c.scale(max(.02, z), max(.02, z)); box(c, -150, -76, 300, 152, 34, rgb('2F3668'), 15); text(c, 'STOP', 0, 34, 104, rgb('FF8A7A')); c.restore(); line(c, [(690, 838), (622, 868)], 14, INK)
    vignette(c, .25, (.25, .08, .05))
def s_next(c, t, u, d):
    """All night."""
    k = ease(ramp(t, turns.at(9), turns.at(12))); w = max(0, math.sin(t * 13)) * (t > turns.at(13)); up = ease(ramp(t, turns.at(12) + .1, turns.at(14))); st = t > turns.at(15) - .05
    dawn2(c, t, 1.20 + (.16 if st else 0) + .04 * u / d, 640, 690, dict(mood='calm' if not st else 'smug', look=(lerp(0, 1.6, k), 0), tilt=.06 * k, blink=1 if turns.at(14) + .1 < t < turns.at(14) + .2 else 0), dict(look=(lerp(.8, -.9, up), lerp(-.5, .1, up)), brow=.9, smile=1 if up > .5 else 0, tilt=.06 * up), snow_=.14, plaster=0.0, mhands=((-.24, 3.60), (lerp(1.02, 1.42, up) + .16 * w, lerp(3.60, .92, up))), mbends=(1, 1 if up > .5 else -1)); vignette(c, .32)
def s_hut(c, t, u, d):
    """Nobody. The stool is still turning."""
    k = ease(u / d); lv = out_back(ramp(t, LV, LV + .12), 1.4) if t > LV else 0.0; j = shake(t, LV + .08, 20)
    with Cam(c, 1.0 + .10 * k, 560, 820, j, .5 * j):
        lgrad(c, 0, 0, 0, H, ((0, '4A2436'), (.62, '7A3440'), (.63, '3A2234'), (1, '1E1424'))); c.paint(); [line(c, [(-40, 90 + 92 * i), (W + 40, 90 + 92 * i)], 7, INK, .28) for i in range(13)]
        c.save(); rr(c, 90, 330, 560, 480, 26); c.clip(); blit(c, hill('dawn'), -260, -90); glow(c, 170, 470, 420, SUN_L, .7); c.restore(); rr(c, 90, 330, 560, 480, 26); c.set_source_rgb(*INK); c.set_line_width(44); c.stroke_preserve(); c.set_source_rgb(*rgb('E9D8C4')); c.set_line_width(20); c.stroke(); line(c, [(370, 340), (370, 800)], 24, INK); line(c, [(370, 340), (370, 800)], 10, rgb('E9D8C4'))
        poly(c, [(110, 830), (640, 830), (900, 1900), (240, 1900)]); c.set_source_rgba(1, .86, .6, .13); c.fill(); lever(c, 846, 640, 190, lv, t); glow(c, 846, 600, 420, rgb('39E08A'), .30 * lv)
        box(c, -60, 1010, 1240, 96, 18, rgb('8E5A48'), 19); line(c, [(-60, 1036), (1180, 1036)], 9, rgb('B8806A')); c.rectangle(-60, 1108, 1240, 130); fillc(c, '5A3238'); mug(c, 196, 1010, 150, t, 1.0); rr(c, 330, 966, 200, 40, 8); fill_stroke(c, PAPER, 11); rr(c, 346, 948, 200, 36, 8); fill_stroke(c, rgb('CBD5EE'), 11)
        an = u * 3.2 - .45 * u * u; stool(c, 560, 1092, 205, an); [(c.new_path(), c.save(), c.translate(560, 1092), c.scale(1, .34), c.arc(0, 0, 168 + 22 * i, a0 + an, a0 + an + .9), c.restore(), c.set_source_rgba(1, 1, 1, .5 - .15 * i), c.set_line_width(9), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for i in (0, 1) for a0 in (0, math.pi)]
    wash(c, (.5, 1, .7), .22 * (1 - (t - LV - .06) / .18)) if 0 < t - LV - .06 < .18 else None; vignette(c, .52, (.06, .02, .05))
def s_again(c, t, u, d):
    """The rope moves."""
    j = -shake(t, GO, .9, 2.2, 6.0); glide(c, t, u, 1.0, 1.0 + .03 * u / d, 'dawn', None, dict(mood='shock', look=(1.2, 0) if u < .30 else (0, -.9)), dict(t=t, wide=1, brow=1, look=(-1.0, 0) if u < .30 else (.0, -.9), sun=1.0), j=j, sw=shake(t, GO, .04, 1.8, 5.0), snow_=.12, plaster=0.0, run=u); vignette(c, .30)

SHOTS = [(0, s_stop), (hook.at(8) - .07, s_down), (call.t0 - .06, s_last), (call.at(7) - .07, s_phone), (call.at(11) - .06, s_nervous), (huh.t0 - .08, s_huh), (title.t0 - .06, s_title), (q1.t0 - .06, s_four), (q1.at(6) - .12, s_pick), (a1.t0 - .02, s_answer), (a1.at(2) - .06, s_liberty), (cold.t0 - .08, s_fingers), (cold.at(11) - .07, s_rub), (pits.at(2) - .05, s_pits),
         (hug.t0 - .07, s_awkward), (hug.at(4) - .07, s_penguins), (hug.at(10) - .07, s_hug), (hug.at(16) - .12, s_hours), (sing.t0 - .08, s_kick), (sing.at(4) - .07, s_sing), (sing.at(6) - .07, s_awake), (ask.t0 - .10, s_ask), (ask.at(6) - .07, s_check), (ask.at(11) - .07, s_guilty), (slip.t0 - .08, s_slip),
         (sun.t0 - .06, s_sunup), (sun.at(5) - .07, s_made), (sun.at(8) - .07, s_slide), (jack.t0 - .06, s_patch), (ride_.t0 - .08, s_sorry), (ride_.at(4) - .07, s_note), (turns.t0 - .08, s_keys), (turns.at(9) - .07, s_next), (end.t0 - .10, s_hut), (GO, s_again)]
STARTS = [a for a, _ in SHOTS] + [TOTAL]

def draw(c, t):
    c.set_source_rgb(*rgb('060A22')); c.paint(); SUNNY[0] = ease(ramp(t, sun.t0 + .2, sun.t0 + 1.2))
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i])
    if f is not s_title: night_clock(c, minute(t), M0, M1, 1.0, math.exp(-((t - sun.t0 - .2) * 2.2) ** 2) * 1.4)
    draw_caption(c, CH, t, hide=('title',))
    if sun.t0 - .06 <= t < sun.t0 + .10: wash(c, (1, .97, .86), .70 * (1 - (t - sun.t0 + .06) / .16))

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/ep06_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
