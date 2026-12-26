"""Episode 25: do not look up. Two tornadoes stand left and right of a farmhouse at night, and one only sees them when the lightning does. He does it by the book: away from the window, lowest floor, smallest room, helmet on. One comes down on his left, one on his right, and nothing happens to the house. Then moonlight goes from window to window.
In the morning every house is still there, and there is a round print on each side of his. It was one step. The storm was its coat, and the moon over the house was its head.
All of it is in the first picture. Clues: the two craters where eyes would be, moonlight that looks for something, a siren that somebody turns off with one finger, and the garden gnome. The gnome does look up. After the moonlight it is gone, there is a round spot in the grass, and at the end it sits on the moon. (There was no full moon on that night at all.)"""
import sys
from assets_storm import *
from assets_cave import soundword
from assets_flood import rain21

PLAN = [('hook', .10, .10), ('call', .05, .16), ('title', .05, .34), ('left', .05, .20), ('good', .05, .12), ('no', .05, .16), ('room', .05, .18), ('train', .05, .30), ('light', .05, .34), ('siren', .05, .30), ('sun', .05, .22), ('one', .05, .34), ('end', .05, 1.85)]
L, TOTAL = timeline('ep25', PLAN); CH = caption_chunks(L); hook, call, title, left, good, no, room, train, light, siren, sun, one, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and ch['t0'] >= hook.at(10) - .05: ch['col'] = EMBER
CH = [ch for ch in CH if ch['key'] != 'title']
SAY['ask'] = SAY['slow'] = SAY['narrator']      # the same man
M0, M1 = 112, 412      # 1:52 AM; 6:52 AM, sunrise in Birmingham, Alabama, on Jan 5
CLOCK = clock([(0, 112), (call.t1, 112.9), (left.at(5) - .1, 113.0), (left.at(5), 113.05), (no.t0, 114.0), (room.t1, 116), (train.t1, 119), (light.t1, 121), (siren.at(2), 124), (siren.at(8) - .1, 125), (siren.at(9), 160), (siren.t1 + .10, 405), (sun.t0 - .02, 411.0), (sun.t0 + .02, 412), (TOTAL, 412.6)])
BOOM1, BOOM2 = train.at(11) + .34, train.at(17) + .34
_now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def at_(x): return x - START[_now[0]]
def step25(t, v=9.0, k=.13, up=.06): p = t * v; return ((-k * math.cos(p), -up * max(0, math.sin(p))), (k * math.cos(p), -up * max(0, -math.sin(p))))
def boom_(t, t0, a): return a * math.exp(-(t - t0) * 6.5) * abs(math.cos((t - t0) * 17)) if t >= t0 else 0.0

# ---------------- 1:52 AM ----------------
def s_hook(c, t, u, d):
    """The whole story is in this picture."""
    k = max(.24, flash25(u, ((-.02, 1), (.62, .95), (1.36, 1), (1.62, .8)))); him = lambda c: head(c, 0, .20, .30, 'scared', look=(math.sin(t * 3), .1), lw=.05, halo=False)
    with Cam(c, lerp(1.10, 1.18, ease(u / d)), 540, 560): master25(c, t, k, bolts=max(0, k - .35) * 1.6, who=him, vane=t * 9); rain21(c, t, .30 + .3 * k, (0, 1))
    vignette(c, .30)
def s_side(c, t, u, d):
    """The same, from his roof."""
    k = max(.20, flash25(u, ((.02, 1), (.62, .9)))); him = lambda c: bust(c, 0, .12, .27, t, mood='scared', look=(math.sin(t * 5), .2), halo=False)
    with Cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 900):
        ceiling25(c, k, dy=-150); moon25(c, 540, 428, 104, t); c.rectangle(-300, 1060, W + 600, 900); fillc(c, fade('0A0F26', '2E2C62', k)); [funnel25(c, 540 + m * 176, 610, 210, 540 + m * 424, 1300, 66, t, k, m * 40, 5 + m, stuff=1.0) for m in (-1, 1)]; hem25(c, k, dy=-150); farmhouse25(c, 540, 2080, 1060, t, .46 + .5 * k, 1, who=him, vane=t * 13); rain21(c, t, .4 + .3 * k)
    vignette(c, .30)
def s_noup(c, t, u, d):
    """He very nearly does."""
    k = max(.30, flash25(u, ((-.02, .9), (.70, 1)))); up = ease(ramp(u, .0, .30)); shut = out_cubic(ramp(u, .42, .56)); s = 2500
    him = lambda c: bust(c, .0, .13 + .02 * shut, .30, t, hands=((lerp(-.5, -.37, shut), lerp(2.2, .10, shut)), (lerp(.5, .37, shut), lerp(2.2, .10, shut))), bends=(-1, 1), mood='shock' if u < .42 else 'cold', look=(0, -1.6 * up * (1 - shut)), halo=False)
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 820):
        c.set_source_rgb(*fade('151B3E', '6E6AB0', k)); c.paint(); farmhouse25(c, 540, 800 + .86 * s, s, t, .5 + .5 * k, .55, who=him); moon25(c, 420, 640, 62, t, halo=.25, lit=.8); c.save(); c.rectangle(384, 568, 312, 464); c.clip(); poly(c, [(384, 1032), (560, 568), (640, 568), (464, 1032)]); fillc(c, (1, 1, 1), .10 + .10 * k); c.restore(); rain21(c, t, .4 + .3 * k)
    vignette(c, .36)
def s_gnome(c, t, u, d):
    """Somebody in the garden does it anyway."""
    k = max(.10, flash25(u, ((.10, 1), (1.02, 1)))); up = 1.0 if u > 1.0 else 0.0
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 500, 860):
        ceiling25(c, k, dy=-60); c.rectangle(-300, 960, W + 600, 1200); lgrad(c, 0, 960, 0, 1500, ((0, fade('10183A', '5E63A6', k)), (1, fade('0A0F26', '2E2C62', k)))); c.fill(); [line(c, [(x, 1240 + 30 * (i % 3)), (x + 10 * math.sin(t * 4 + i), 1190 + 30 * (i % 3))], 9, fade('16234A', '7F8AD0', k)) for i, x in enumerate(range(-40, 1160, 37))]
        funnel25(c, 40, 380, 230, -70, 1130, 80, t, k, -40, 3); farmhouse25(c, 1010, 1190, 1180, t, .44 + .5 * k, 1); soft(c, 420, 1204, 200, 34, INK, .6); gnome25(c, 420, 1206, 470, .42 + .58 * k, t, 0, up); soft(c, 440, 800, 300, 300, (.8, .86, 1), .20 * up); rain21(c, t, .35 + .3 * k, (0, 1))
    if u > 1.0 and k > .2: soundword(c, '!', 640, 640, 150, SUN_L, u - 1.02, .6, 0, -20)
    vignette(c, .36)
def s_siren(c, t, u, d):
    """The siren."""
    k = max(.16, flash25(u, ((.30, .8), (1.25, .6))))
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 640):
        ceiling25(c, k, dy=-120); hem25(c, k, dy=-120); c.rectangle(-300, 1080, W + 600, 900); fillc(c, fade('0A0F26', '3B3A78', k)); [little25(c, x, 1130 + 24 * (i % 2), 190, i, .30 + .5 * k, .9 if i in (1, 4) else 0) for i, x in enumerate((60, 250, 440, 820, 1010))]; siren25(c, 610, 700, 330, t * 2.1, .60 + .4 * k, 1, t); rain21(c, t, .4 + .3 * k)
    vignette(c, .34)
def noon_(c, t, him=True):
    day25(c, t); mailbox25(c, 930, 1210, 150); (hero(c, 330, 1196, 440, facing=1, pack=False, hands=((-.13, .17), (.25, -.12 + .008 * math.sin(t * 6))), mood='calm', look=(1, -.5)) if him else None)
def s_day(c, t, u, d):
    """By day: oh, look, a tornado."""
    with Cam(c, lerp(1.0, 1.04, ease(u / d)), 540, 800): noon_(c, t)
    vignette(c, .10)
def s_night(c, t, u, d):
    """The same place, the same tornado."""
    noon_(c, t); y = lerp(-60, H + 20, out_cubic(ramp(u, .02, .24))); c.rectangle(-10, -10, W + 20, y + 10); fillc(c, '03050F', .985); c.rectangle(-10, y - 14, W + 20, 14); fillc(c, '1B2650')
    if u > .22: hd = (330, 1196 - .32 * 440 - .24 * 440 - .185 * 440); eyes25(c, hd[0] + 6, hd[1], 81, t, 0, 0, .15, .9, (.9 * math.sin(t * 5), -.2)); text(c, '?', 760, 800, 260 * out_back(ramp(u, .40, .58), 2), SUN_L, stroke=16) if u > .42 else None
def s_nobody(c, t, u, d):
    """Something goes by, and one only notices that the lights are gone."""
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 840): k = flash25(u, ((on(call, 16) + .10, 1),)); lights25(c, t, lerp(-190, 800, u / d), k); rain21(c, t, .16 + .3 * k, (0, 1))
    vignette(c, .30)
def s_dark(c, t, u, d):
    """One in each eye."""
    a, b = on(call, 21), on(call, 24); k = flash25(u, ((a - .02, 1), (b + .02, 1), (b + .42, .8))); dk = 1 - k
    with Cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 830):
        wall25(c, k * .8); bust(c, 540, 850, 330, t, pack=False, mood='shock', halo=False); wash(c, (.015, .02, .06), .90 * dk); eyes25(c, 540, 850, 330, t, k, .5, .30 * dk, 1.0, (.4 * math.sin(t * 2.2), .1))
    vignette(c, .30)
def s_title(c, t, u, d):
    k = max(.14, flash25(u, ((.0, .8), (.95, .5))))
    with Cam(c, 1.10, 540, 900): master25(c, t, k, vane=t * 9); rain21(c, t, .4, (0, 1))
    wash(c, (.02, .02, .10), .45); title_words(c, u - .05, 800) if u > .05 else None; vignette(c, .44)

# ---------------- left, right ----------------
WX, WY, WW, WH = 170, 400, 740, 690
def arrow25(c, x, y, m, k, no_):
    """An arrow, and a cross on it."""
    if k > .02: z = out_back(k, 1.8); c.save(); c.translate(x, y); c.scale(m * z, z); poly(c, [(-92, -26), (18, -26), (18, -66), (98, 0), (18, 66), (18, 26), (-92, 26)]); fill_stroke(c, rgb('FFC93A'), 12, INK); c.restore()
    if no_ > 0: cross_(c, x, y, 58, no_)
def looks25(c, t, k, g, marks, hand=None, globe=True):
    wall25(c, k); window25(c, WX, WY, WW, WH, t, k, g, marks, globe=globe, sway=1)
def s_flash1(c, t, u, d):
    """He draws a line on each side of them."""
    k = flash25(u, ((.05, 1), (.30, .9), (.62, .7), (.98, .5))); k = max(.05, k); mk = ramp(u, .34, 1.34)
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 760):
        looks25(c, t, k, .06, mk); q = min(3, int(mk * 4)); f = clamp(mk * 4 - q); cx = WX + WW * ((.29, .29, .71, .71)[q] + (-1, 1, -1, 1)[q] * .062); hy = lerp(WY + WH * .22, WY + WH * .70, f)
        hx, hy = (cx, hy) if .30 < u < 1.42 else (lerp(cx, 1250, ease(ramp(u, 1.42, 1.62))), lerp(hy, 1400, ease(ramp(u, 1.42, 1.62)))) if u >= 1.42 else (lerp(1250, cx, ease(ramp(u, .08, .30))), lerp(1400, hy, ease(ramp(u, .08, .30))))
        (marker25(c, hx + 62, hy + 88, 92, -.60), arm3(c, (1330, 1560), (max(1000, hx + 290), max(hy + 350, 1130)), (hx + 74, hy + 104), 210)) if u < 1.62 else None
        if k < .5: [line(c, [(WX + WW * (m + s_ * .062), WY + WH * .22), (WX + WW * (m + s_ * .062) + 3 * s_, WY + WH * .22 + WH * .48 * clamp(mk * 4 - j))], 7, rgb('FF6A74'), .9) for j, (m, s_) in enumerate(((.29, -1), (.29, 1), (.71, -1), (.71, 1))) if mk * 4 > j]
    b = on(left, 4); arrow25(c, 540, 1166, -1, ramp(u, b - .72, b - .5), u - b + .02); vignette(c, .34)
def s_flash2(c, t, u, d):
    """The lines still fit. They do not."""
    k = max(.05, flash25(u, ((.05, 1), (.36, 1), (.80, .8), (1.22, .6))))
    with Cam(c, lerp(1.05, 1.10, ease(u / d)), 540, 760):
        looks25(c, t, k, .40, 1)
        if k < .5: [line(c, [(WX + WW * (m + s_ * .062), WY + WH * .22), (WX + WW * (m + s_ * .062) + 3 * s_, WY + WH * .70)], 7, rgb('FF6A74'), .9) for m, s_ in ((.29, -1), (.29, 1), (.71, -1), (.71, 1))]
    b = on(left, 9); arrow25(c, 540, 1166, 1, ramp(u, b - .72, b - .5), u - b + .02); vignette(c, .34)
def s_good(c, t, u, d):
    """Good news!"""
    k = max(.10, flash25(u, ((.80, .5),))); q = out_back(ramp(u, .06, .28), 1.6)
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 820):
        looks25(c, t, k, .46, 1); y = 860 - 14 * abs(math.sin(t * 9)) * (u < .8); bust(c, 540, y, 214, t, pack=False, hands=((lerp(-1.0, -.20, q), lerp(3.0, 1.42, q)), (lerp(1.0, .20, q), lerp(3.0, 1.42, q))), bends=(-1, 1), mood='happy', talk=.8 * abs(math.sin(t * 11)) if u < .86 else 0, halo=False, tilt=.07 * math.sin(t * 5))
    vignette(c, .30)
def s_no(c, t, u, d):
    """No."""
    k = max(.12, flash25(u, ((.02, 1), (.16, 1), (.34, .9))))
    with Cam(c, lerp(1.06, 1.18, out_cubic(u / d)), 540, 760, rot=.02 * math.sin(u * 40) * math.exp(-u * 6)): looks25(c, t, k, .80, 1, globe=False); hero(c, 540, 1560, 860, face=False, pack=False, hands=((-.20, .10), (.20, .10)))
    vignette(c, .34)
def strip25(c, x, y, w, h, t, k, g):
    """One of them between two lines on the glass."""
    c.save(); rr(c, x, y, w, h, 16); c.clip(); hz = y + h * .66; lgrad(c, 0, y, 0, hz, ((0, fade('060A1E', '4A479C', k)), (.6, fade('0F1738', '9A92E6', k)), (1, fade('22305A', 'E4DCFF', k)))); c.paint(); c.rectangle(x, hz, w, h); lgrad(c, 0, hz, 0, y + h, ((0, fade('131C40', '6A66B4', k)), (1, fade('0A0F26', '2E2C62', k)))); c.fill(); R = random.Random(5)
    for i in range(9): _q = R.uniform(.20, .34) * w; _px = x - 30 + i * (w + 60) / 8; c.new_path(); c.arc(_px, y - _q * .1, _q, 0, 2 * math.pi); fillc(c, fade('11183A', '8A83D6', k)); c.new_path(); c.arc(_px - _q * .1, y - _q * .3, _q * .9, 0, 2 * math.pi); fillc(c, fade('1C254F', 'A59DEC', k))
    cx = x + w / 2; hw = lerp(.045, .40, g) * w; fy = lerp(hz + 2, y + h * 1.05, g ** 1.2); funnel25(c, cx, y + 20, hw * 1.55, cx, fy, hw * .50, t, k, hw * .12, 3, dust=lerp(.8, 1.2, g), stuff=.5)
    [(line(c, [(cx + m * w * .20, y + h * .22), (cx + m * w * .20, y + h * .72)], 17, rgb('7A1220')), line(c, [(cx + m * w * .20, y + h * .22), (cx + m * w * .20, y + h * .72)], 10, rgb('FF4A55'))) for m in (-1, 1)]; c.restore(); rr(c, x, y, w, h, 16); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*PAPER); c.set_line_width(12); c.stroke()
def s_three(c, t, u, d):
    """Three looks, one minute apart: the same place on the glass, and every time bigger."""
    wall25(c, .10); ts = (.02, .36, .72)
    with Cam(c, lerp(1.0, 1.04, ease(u / d)), 540, 760):
        for i, (g, a) in enumerate(zip((.05, .42, 1.0), ts)):
            q = out_back(ramp(u, a, a + .2), 1.4); x = 44 + i * 340
            if q < .03: continue
            with Cam(c, q, x + 156, 760): strip25(c, x, 400, 312, 760, t, max(.62, flash25(u - a, ((.02, 1), (.5, .9), (1.0, .9)))), g); text(c, ('1:52', '1:53', '1:54')[i], x + 156, 374, 74, SUN_L if i == 2 else PAPER, stroke=9)
    vignette(c, .20)
def s_sight(c, t, u, d):
    """What does not move on the glass moves along your eye."""
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 800): sight25(c, t, ease(u / d) * 1.0); pill(c, 'YOU', 540, 1142, 58, out_back(ramp(u, .15, .35)), EMBER)
    vignette(c, .30)

# ---------------- where one goes ----------------
def s_away(c, t, u, d):
    """Go!"""
    k = max(.14, flash25(u, ((.12, 1), (.95, .8)))); r = ramp(u, .22, d); x = lerp(500, 1010, ease(r) ** .9)
    with Cam(c, lerp(1.0, 1.05, u / d), 540, 800):
        wall25(c, k); c.rectangle(-300, 1190, W + 600, 900); lgrad(c, 0, 1190, 0, 1700, ((0, fade('3A2636', '9A7050', k)), (1, fade('1E1626', '5E4456', k)))); c.fill(); line(c, [(-300, 1190), (1400, 1190)], 9, INK); window25(c, 110, 470, 470, 470, t, k, .92, 0, rattle=1, sway=3, curtains=1.0)
        rr(c, 880, 560, 260, 632, 8); fill_stroke(c, fade('0C1130', '4A3A5C', k), 10, INK); [puff(c, 300 + 40 * i + 260 * ramp(u, .1, .9), 990 + 30 * math.sin(i * 2 + t * 6), 12, (.8, .85, 1), .4) for i in range(5)]
        if u < .24: hero(c, 470, 1262, 560, pack=False, mood='shock', look=(-1, -.2), hands=((-.24, -.06), (.22, -.10)), lean=.12)
        else: [line(c, [(x - 190 - 50 * i, 930 + 90 * i), (x - 330 - 60 * i, 930 + 90 * i)], 11, (1, 1, 1), .55) for i in range(3)]; hero(c, x, 1262, 560, pack=False, mood='scared', look=(1, .1), lean=.24, feet=step25(t, 17, .19, .10), hands=((-.20 - .08 * math.sin(t * 17), .02), (.20 + .08 * math.sin(t * 17), .04)))
    vignette(c, .30)
def s_low(c, t, u, d):
    """Down the stairs, and into the smallest room there is."""
    k = max(.12, flash25(u, ((.55, .8), (1.55, .8)))); b = on(room, 8); f = lerp(0, .84, ease(ramp(u, .06, b - .05))) if u < b else lerp(.84, 1, ease(ramp(u, b, b + .26))); inn = ramp(u, b + .30, b + .46)
    with Cam(c, lerp(1.02, 1.0, ease(ramp(u, 0, b))) * lerp(1, 1.34, ease(ramp(u, b + .05, d))), 640, 1080):
        ceiling25(c, k); ground25(c, k)
        def him(c, X):
            if inn < .98: px, py, fc = route25(f); sh_ = 1 - inn; hero(c, *X(px, py), 150 * lerp(.96, 1, sh_), pack=False, facing=fc, mood='scared', feet=step25(t, 19, .17, .10), hands=((-.16, .04 * math.sin(t * 17)), (.18, -.04 * math.sin(t * 17))), lean=.14 * fc)
        cut25(c, 520, 1186, 690, t, k, 1, him=him if inn < .5 else None, dots=ramp(u, .0, b), closetlit=ramp(u, b + .02, b + .2)); rain21(c, t, .25, (0, 1))
    vignette(c, .28)
def slat_(c, t, k, col=(1, .84, .56), off=.2, dark=.34): slats25(c, -400, W + 400, 318, 1318, 13, k, col, off, .40, dark)
def s_helmet(c, t, u, d):
    """Helmet on, over the cap. Arms over the neck."""
    a, b = on(room, 11), on(room, 12); q = out_cubic(ramp(u, a - .16, a + .08)) if u < a + .08 else 1; g = ease(ramp(u, b - .04, b + .26)); hop = 8 * math.exp(-(u - a - .08) * 14) if u > a + .08 else 0
    with Cam(c, lerp(1.0, 1.07, ease(u / d)), 470, 860):
        closet25(c, t, .62, look=-1); y = 850 + hop; bust(c, 440, y, 186, t, pack=False, hands=((lerp(-1.05, -.50, g), lerp(2.7, 1.12, g)), (lerp(1.05, .50, g), lerp(2.7, 1.12, g))), bends=(-1, 1) if g > .3 else (1, -1), front=(True, True), mood='scared' if u < a + .1 else 'calm' if g < .9 else 'scared', look=(0, -1 if u < a else .1), halo=False); bikehelm25(c, 440, y, 186, 0, 1, max(.02, q)) if u > a - .16 else None; slat_(c, t, .8, dark=.22)
    vignette(c, .34)

# ---------------- here it comes ----------------
def s_train(c, t, u, d):
    """It goes by like the windows of a night train."""
    j = ramp(u, 0, .4); x0 = (t * 2300) % 420
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 470, 860, dx=5 * j * math.sin(t * 71), dy=4 * j * math.sin(t * 57 + 1)):
        closet25(c, t, .52, jolt=.7 * j, look=-1, tip=.03 * math.sin(t * 50) * j); y = 850 + 3 * math.sin(t * 63); bust(c, 440, y, 186, t, pack=False, hands=((-.50, 1.12), (.50, 1.12)), bends=(-1, 1), mood='cold', look=(-.8 + 1.6 * ((t * 1.1) % 1), 0), shiver=1, halo=False); bikehelm25(c, 440, y, 186, .02 * math.sin(t * 49), .95)
        wash(c, (.02, .03, .10), .30); c.save(); c.rectangle(0, 0, 0, 0); [c.rectangle(-420 + x0 + 420 * i, -100, 270, H) for i in range(5)]; c.clip(); slats25(c, -400, W + 400, 318, 1318, 13, 1.25, (1, .90, .66), .2, .46, .0); c.restore(); [puff(c, (i * 173) % 1080, (300 + (t * 260 + i * 97) % 900), 4, (1, .95, .85), .5) for i in range(16)]
    vignette(c, .40)
def lands25(c, t, u, side, t0, z, fx):
    """One foot of it comes down next to the house."""
    v = t - t0; g = ease(ramp(v, -1.25, 0)); k = max(.18, flash25(v, ((-1.05, .7), (-.02, 1), (.16, .8)))); hop = boom_(t, t0, 34); m = -1 if side == 'l' else 1
    with Cam(c, z, fx, 760, dx=shake(t, t0, 14), dy=shake(t + .01, t0, 18)):
        ceiling25(c, k); moon25(c, 540, 388, 96, t, -.0 + .5 * m * ramp(v, -1.0, -.2)); ground25(c, k); lg = (g, 0) if side == 'l' else (1, g)
        for s_, gg in zip('lr', lg):
            x0, y0, w0, x1, y1, w1, b = LEG[s_]; off = 0 if gg >= 1 or v > 0 else (1 - gg) * 160 * (1 if s_ == 'r' else -1)
            if gg > .02: funnel25(c, x0, y0, w0, x1 + off, y1, w1, t, k, b, 3 if s_ == 'l' else 8, grow=gg if gg < 1 else 1, dust=1 + 2.0 * math.exp(-v * 4) * (v > 0) * (s_ == side))
        hem25(c, k); farmhouse25(c, 540, 1190 - hop, 300, t, .44 + .5 * k, 1 if v < 0 or v > .12 else .2, vane=t * 15, shake_=.02 * m * math.exp(-max(0, v) * 7) * math.sin(max(0, v) * 40) if v > 0 else 0); gnome25(c, GN25[0], GN25[1] - hop * 1.6, GN25[2], .42 + .5 * k, t, 0, 1); wheat25(c, t, k)
        if v > 0: q = out_cubic(v / .5); x = LEG[side][3]; [puff(c, x + math.cos(a) * 330 * q, 1180 + math.sin(a) * 60 * q - 30 * q, 40 + 40 * q, fade('26305F', '9A92E6', k), .55 * (1 - q * .8)) for a in [i * math.pi / 9 for i in range(18)]]
        rain21(c, t, .3 + .3 * k, (0, 1))
def s_left(c, t, u, d): lands25(c, t, u, 'l', BOOM1, lerp(1.13, 1.04, ease(u / d)), 420); soundword(c, 'BOOM', 262, 960, 128, PAPER, t - BOOM1, .9, 0, -10, -.08, .3, 1, .012) if t > BOOM1 else None; vignette(c, .28)
def s_right(c, t, u, d): lands25(c, t, u, 'r', BOOM2, lerp(1.13, 1.04, ease(u / d)), 660); soundword(c, 'BOOM', 818, 960, 128, PAPER, t - BOOM2, .9, 0, -10, .08, .3, 1, .012) if t > BOOM2 else None; vignette(c, .28)
def jolt25(c, t, u, d, n):
    """Everything in the closet jumps."""
    h = 90 * math.sin(math.pi * clamp(u / .34)) * (1 if n == 1 else 1.25); j = math.exp(-u * 5)
    with Cam(c, 1.10, 470, 860, dx=9 * j * math.sin(u * 70), dy=12 * j * math.cos(u * 62)):
        closet25(c, t, .60, jolt=1.6 * j, vac=False, look=0); vac25(c, 868, 1262 - h * .8, 250, .78, t, -1, .10 * math.sin(u * 20) * j); y = 850 - h; bust(c, 440, y, 186, t, pack=False, hands=((-1.55, .35), (1.55, .35)), bends=(-1, 1), mood='shock', look=(0, .6), halo=False); bikehelm25(c, 440, y - h * .22, 186, .05 * math.sin(u * 30))
        if n == 2: q = ease(ramp(u, .02, .30)); c.save(); c.translate(868, lerp(560, 1262 - 250 * 1.0 - h * .8, q)); c.rotate(lerp(-1.2, .06, q)); path(c, ('M', -118, 8), ('C', -60, 26, 60, 26, 118, 8), ('C', 70, -10, 66, -20, 60, -84), ('C', 20, -104, -20, -104, -60, -84), ('C', -66, -20, -70, -10, -118, 8), 'Z'); fill_stroke(c, rgb('5E4A8E'), 10, INK); line(c, [(-62, -30), (62, -30)], 14, SUN); c.restore()
        [puff(c, 90 + (i * 137) % 900, 330 + 700 * ((u * 1.4 + i * .137) % 1), 6, (1, .95, .85), .7) for i in range(18)]; slat_(c, t, .9 * (1 if n == 1 or u > .1 else .2), (.80, .86, 1), dark=.20)
    vignette(c, .34)
def s_jolt1(c, t, u, d): jolt25(c, t, u, d, 1)
def s_jolt2(c, t, u, d): jolt25(c, t, u, d, 2)
def s_fine(c, t, u, d):
    """One on the left, one on the right, and the house is fine."""
    k = max(.22, flash25(u, ((.04, .9), (.80, .8)))); b = on(train, 22)
    with Cam(c, lerp(1.08, 1.0, ease(u / d)), 540, 700): master25(c, t, k, vane=t * 3, stuff=.3, gn=False); gnome25(c, *GN25, .42 + .5 * k, t, 0, 1); rain21(c, t, .3, (0, 1))
    if u > b: tick_(c, 540, 1080, 62, u - b)
    vignette(c, .28)

# ---------------- somebody looks for something ----------------
MOONL = (.80, .88, 1)
def s_stripes(c, t, u, d):
    """Light comes up through the slats."""
    q = ramp(u, .30, 1.3)
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 470, 860):
        closet25(c, t, .40, look=-1); vac_hat(c, 868, 1262); bust(c, 440, 850, 186, t, pack=False, hands=((-.50, 1.12), (.50, 1.12)), bends=(-1, 1), mood='scared', look=(.1, lerp(.9, -.6, q)), halo=False); bikehelm25(c, 440, 850, 186); wash(c, (.02, .03, .12), .42 * (1 - .4 * q))
        c.save(); c.rectangle(-400, lerp(1330, 300, ease(q)), W + 800, 1100); c.clip(); slats25(c, -400, W + 400, 318, 1318, 13, 1.15, MOONL, .2, .42, .0); c.restore()
    vignette(c, .40)
def vac_hat(c, x, y, lit=.72, look=-1.0, sleepy=0.0):
    vac25(c, x, y, 250, lit, 0, look, 0, sleepy); c.save(); c.translate(x, y - 250); c.rotate(.06); path(c, ('M', -118, 8), ('C', -60, 26, 60, 26, 118, 8), ('C', 70, -10, 66, -20, 60, -84), ('C', 20, -104, -20, -104, -60, -84), ('C', -66, -20, -70, -10, -118, 8), 'Z'); fill_stroke(c, mt('5E4A8E', lit), 10, INK); line(c, [(-62, -30), (62, -30)], 14, mt('F2C24E', lit)); c.restore()
PANES = ((.33, -.25), (.32, -.60), (0, -.86), (-.32, -.60), (-.33, -.25))
def s_beam(c, t, u, d):
    """Window by window."""
    T = [.02, .44, .84, 1.20, 1.54]; P = [(540 + a * 300, 1190 + b * 300) for a, b in PANES]; i = max([j for j in range(5) if u >= T[j]] or [0]); f = ease(ramp(u, T[i], T[i] + .20)); A = P[max(0, i - 1)] if i else (1000, 1180); x, y = lerp(A[0], P[i][0], f), lerp(A[1], P[i][1], f); tn = clamp((x - 540) / 260, -1, 1); g = ease(ramp(u, d - .16, d)); x, y = lerp(x, GN25[0], g), lerp(y, GN25[1] - 40, g)
    with Cam(c, lerp(1.02, 1.12, ease(u / d)), 500, 760):
        master25(c, t, .16, turn=tn * .55, gn=False, stuff=0, wins=[.8] * 5); gnome25(c, *GN25, .5, t, 0, 1); beam25(c, 540 + tn * 24, 400, x, y, 52, 1.15, 1.1); soft(c, x, y, 120, 120, (.9, .95, 1), .55)
    vignette(c, .34)
def s_taken(c, t, u, d):
    """It looked up."""
    g = ramp(u, .18, d + .08); y = 1206 - 900 * g ** 1.9; k = .22; sw = .16 * math.sin(u * 9) * min(1, g * 4)
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 500, 860):
        ceiling25(c, k, dy=-60); c.rectangle(-300, 960, W + 600, 1200); lgrad(c, 0, 960, 0, 1500, ((0, fade('10183A', '5E63A6', k)), (1, fade('0A0F26', '2E2C62', k)))); c.fill(); [line(c, [(x, 1240 + 30 * (i % 3)), (x + 10 * math.sin(t * 4 + i), 1190 + 30 * (i % 3))], 9, fade('16234A', '7F8AD0', k)) for i, x in enumerate(range(-40, 1160, 37))]
        funnel25(c, 40, 380, 230, -70, 1130, 80, t, k, -40, 3, spin=.4, stuff=0); farmhouse25(c, 1010, 1190, 1180, t, .52, 1); beam25(c, 470, -100, 420, 1204, 210, 1.1, .20); oval(c, 420, 1206, 118 - 30 * g, 22); fillc(c, '0A1230', .75)
        c.save(); c.translate(420, y); c.rotate(sw); gnome25(c, 0, 0, 470, 1, t, 0, 1); c.restore(); [puff(c, 420 + 170 * math.sin(i * 2.4), 1200 - ((u * 620 + i * 140) % 1000), 7 - .3 * i, (.92, .96, 1), .75) for i in range(12)]
    vignette(c, .36)
def s_found(c, t, u, d):
    """It stops at him. And then it blinks."""
    bl = max(0, 1 - abs(u - .34) / .09) if u < .5 else max(0, 1 - abs(u - .60) / .07); y = lerp(-150, 0, out_cubic(ramp(u, 0, .16)))
    with Cam(c, lerp(1.10, 1.24, ease(u / d)), 440, 850):
        closet25(c, t, .40, look=-1); vac_hat(c, 868, 1262); bust(c, 440, 850, 186, t, pack=False, hands=((-.50, 1.12), (.50, 1.12)), bends=(-1, 1), mood='shock', look=(0, -.1), halo=False); bikehelm25(c, 440, 850, 186); wash(c, (.02, .03, .12), .40 + .45 * bl)
        if bl < .9: c.save(); q = 1 - bl; c.translate(440, 850 + y); c.scale(1, max(.03, q)); c.new_path(); c.arc(0, 0, 420, 0, 2 * math.pi); c.restore(); c.save(); c.clip(); slats25(c, -400, W + 400, 318, 1318, 13, 1.5, MOONL, .2, .46, .0); c.restore()
    vignette(c, .44)

# ---------------- not yet ----------------
def s_stop(c, t, u, d):
    """Somebody has turned it off."""
    b = on(siren, 2); k = .22; g = ease(ramp(u, .06, b)); A0 = 1.15; ang = lerp(A0 + 4.0, A0, out_cubic(ramp(u, 0, b + .04))); hx, hy = 480, 860; tx, ty = lerp(1300, hx + 108, g), lerp(300, hy - 262, g) + 5 * math.sin(t * 5)
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 760):
        ceiling25(c, k, dy=-120); hem25(c, k, dy=-120); c.rectangle(-300, 1080, W + 600, 900); fillc(c, fade('0A0F26', '3B3A78', k)); [little25(c, x, 1130 + 24 * (i % 2), 190, i, .36, .9 if i in (1, 4) else 0) for i, x in enumerate((60, 250, 660, 840, 1020))]; siren25(c, hx, hy, 330, ang, .74, max(0, 1 - ramp(u, b - .5, b)), t)
        windarm25(c, [(1500, 330), (1150, 250), (tx + 260, ty - 190), (tx, ty)], 104, 34, t, 4, 'night', .7, .62); [_lump25(c, tx + dx, ty + dy, q) for dx, dy, q in ((-44, 40, 40), (30, 46, 38), (0, 0, 60), (-6, 70, 34))]
    vignette(c, .32)
def _lump25(c, x, y, r): c.new_path(); c.arc(x, y, r + 6, 0, 2 * math.pi); fillc(c, '2B3470'); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fillc(c, '7E88C8'); c.new_path(); c.arc(x - r * .15, y - r * .25, r * .75, 0, 2 * math.pi); fillc(c, '9AA4DE')
def door25(c, t, lit, open_=0.0, x=250, y=330, w=580, h=900):
    """The slatted door from inside."""
    c.rectangle(-300, -300, W + 600, H + 600); fillc(c, mt('4A3A5C', lit)); rr(c, x - 40, y - 40, w + 80, h + 80, 8); fill_stroke(c, mt('6A4632', lit), 11, INK); rr(c, x, y, w, h, 6); fill_stroke(c, mt('E8E2F0', lit), 9, INK); [(rr(c, x + 60, y + 60 + 50 * i, w - 120, 34, 6), fill_stroke(c, mt('C9CBE4', lit), 6, INK)) for i in range(16)]; c.new_path(); c.arc(x + w - 34, y + h * .53, 27, 0, 2 * math.pi); fill_stroke(c, mt('FFC93A', lit), 9, INK)
def s_clear(c, t, u, d):
    """Quiet does not mean safe."""
    q = ease(ramp(u, .02, .42)); b = on(siren, 6); back = ease(ramp(u, b + .20, b + .5)); hx, hy = lerp(300, 770, q) - 260 * back, lerp(1500, 816, q) + 330 * back
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 640, 800): door25(c, t, .52); arm3(c, (120, 2050), (lerp(120, 330, q) - 60 * back, 1500 + 120 * back), (hx, hy), 250)
    if u > b - .04: cross_(c, 760, 800, 104, u - b + .04)
    vignette(c, .36)
def s_stay(c, t, u, d):
    """Four and a half hours with a vacuum cleaner."""
    q = ease(ramp(u, .18, d - .12)); col = mix(MOONL, (1, .74, .42), q); sl = ramp(u, .4, .7); rock = 5 * math.sin(t * 2)
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 960):
        closet25(c, t, lerp(.44, .62, q), look=-1, vac=False); vac_hat(c, 800, 1250, .74, -1, sl); S = 560; R_ = S * .27; hx, hy = 440, 1236 - S + R_ * 1.34; sit(c, 440, 1236, S, t, hug=1, mood='tired', blink=1 if u > .72 else 0, tilt=.12 * sl, halo=False); bikehelm25(c, hx + 2, hy, R_, .12 * sl); slats25(c, -400, W + 400, 318, 1318, 13, 1.0, col, (.2 + u * .9) % 1, .42, lerp(.32, .16, q))
    vignette(c, .36)

# ---------------- 6:52 AM ----------------
def s_sun(c, t, u, d):
    """Morning light has the right colour."""
    b = on(sun, 1); k = ease(ramp(u, b - .30, b + .7)); SUNNY[0] = k; w = ease(ramp(u, b + .62, b + .92))
    with Cam(c, lerp(1.0, 1.08, ease(u / d)), 470, 860):
        closet25(c, t, lerp(.6, 1, k), look=-1, vac=False); vac_hat(c, 868, 1262, lerp(.72, 1, k), -1, 1 - ramp(u, .5, .8)); bust(c, 440, 850, 186, t, pack=False, hands=((-1.0, 3.2), (1.0, 3.2)), mood='tired' if u < b else 'calm' if u < b + .5 else 'happy', blink=1 if u < .28 else 0, look=(0, -.2), halo=k > .4); bikehelm25(c, 440, 850, 186, 0, 1); slats25(c, -400, W + 400, 318, 1318, 13, lerp(.7, 1.1, k), (1, .80, .46), .2, lerp(.40, .62, k), .20 * (1 - k)); soft(c, 100, 760, 900, 900, (1, .88, .60), .55 * k)
    if w > .01: wash(c, (1, .96, .84), w)
    vignette(c, .20 * (1 - k))
def s_houses(c, t, u, d):
    """One, two, three, four, five."""
    SUNNY[0] = 1.0; pan = lerp(0, 840, ease(u / d) * .8 + .2 * u / d); street25(c, t, pan, ticks=u - .12)
    if u < .22: wash(c, (1, .96, .84), 1 - u / .22)
    vignette(c, .06)
def s_circles(c, t, u, d):
    """The camera goes up."""
    SUNNY[0] = 1.0; z = lerp(2.7, 1.0, ease(ramp(u, .10, 1.75))); him = lambda c: top25(c, 512, 962, 26, t, -.5 + 1.0 * math.sin(t * 2.0))
    with Cam(c, z, 540, 800, rot=lerp(-.10, 0, ease(u / 1.7))): farm25(c, t, 1, him, r=158)
    a = on(sun, 18); b = on(sun, 21)
    for m, t0 in ((-1, a), (1, a + .22)):
        q = ramp(u, t0, t0 + .30)
        if q > 0 and z < 1.25: c.new_path(); c.arc(540 + m * 372 * z, 800 - 30 * z, 176 * z, -math.pi / 2, -math.pi / 2 + 2 * math.pi * q); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(20); c.set_source_rgb(*INK); c.stroke_preserve(); c.set_line_width(11); c.set_source_rgb(*rgb('FF4A55')); c.stroke()
    vignette(c, .06)
def top25(c, x, y, r, t, a=0.0):
    """He, from above: a cap, two shoulders."""
    c.save(); c.translate(x, y); oval(c, r * .5, r * .5, r * 1.6, r * .9); fillc(c, (.2, .3, .2), .30); c.rotate(a); oval(c, 0, 0, r * 1.45, r * .72); fill_stroke(c, TEAL, r * .18); [(c.new_path(), c.arc(m * r * 1.35, r * .15, r * .30, 0, 2 * math.pi), fill_stroke(c, EMBER, r * .14)) for m in (-1, 1)]; path(c, ('M', -r * .55, r * .5), ('C', -r * .5, r * 1.55, r * .5, r * 1.55, r * .55, r * .5), 'Z'); fill_stroke(c, mix(EMBER, INK, .14), r * .16); c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); fill_stroke(c, EMBER, r * .18); [line(c, [(0, 0), (math.cos(q) * r * .9, math.sin(q) * r * .9)], r * .06, mix(EMBER, INK, .3)) for q in (.5, 2.6, 4.7)]; c.new_path(); c.arc(0, 0, r * .14, 0, 2 * math.pi); fillc(c, mix(EMBER, INK, .25)); c.restore()
def morning25(c, t, k=1.0):
    dawnsky25(c, t, HZ25, (150, -30), k); ground25(c, tod='dawn')
def flat25(c, x, y, r, seed): c.save(); c.translate(x, y); c.scale(1, .27); crop25(c, 0, 0, r, seed, 1); c.restore()
def s_each(c, t, u, d):
    """Where they stood."""
    SUNNY[0] = 1.0; b = on(sun, 25); look = -1 if u < b else 1; q = out_back(ramp(u, .06, .26), 1.6); q2 = out_back(ramp(u, b, b + .2), 1.6)
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 1000):
        morning25(c, t); farmhouse25(c, 540, 1130, 300, t, 1, 0, door=1, vane=.4); [flat25(c, 540 + m * 372, 1196, 176, 4 + m) for m in (-1, 1)]; hero(c, 540, 1226, 330, pack=False, mood='calm' if u < b + .3 else 'shock', look=(look, .2), hands=((lerp(-.15, -.30, q), lerp(.19, -.03, q)), (lerp(.15, .30, q2), lerp(.19, -.03, q2)))); bikehelm25(c, 540, 1226 - 330 * .745, 330 * .185)
        c.new_path(); c.save(); c.translate(GN25[0] + 34, 1150); c.scale(1, .3); c.arc(0, 0, 28, 0, 2 * math.pi); c.restore(); fillc(c, 'E9E0A0'); wheat25(c, t, 0, 'dawn', 1640, .35)
    vignette(c, .08)

# ---------------- one step ----------------
def s_not(c, t, u, d):
    """Look at the first picture again, but from the bottom to the top."""
    k = max(.34, flash25(u, ((.0, 1), (.72, .9), (1.38, 1)))); q = ease(ramp(u, .22, 1.62)); y = lerp(1010, 388, q)
    with Cam(c, lerp(1.36, 2.7, ease(ramp(u, .4, d))), 540, y, dy=lerp(900, 750, q) - y): master25(c, t, k, vane=t * 7, bolts=max(0, k - .4) * 1.4, gn=False); rain21(c, t, .3, (0, 1))
    vignette(c, .34)
def s_step(c, t, u, d):
    """It has been all over the county, and has not stepped on anybody."""
    SUNNY[0] = 1.0; z = lerp(4.4, 1.04, ease(ramp(u, .0, 1.02))); trail25(c, t, z, walk=lerp(.30, 1.02, ramp(u, .10, 1.30)))
    vignette(c, .10)
def s_up(c, t, u, d):
    """From up there."""
    SUNNY[0] = 1.0; b = on(end, 3); q = out_back(ramp(u, b - .16, b + .10), 1.5)
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 800):
        c.save(); c.translate(540, 800); c.scale(4.6, 4.6); c.translate(-540, -962); farm25(c, t, 1, r=158); c.restore(); r = 118
        if q < .30: top25(c, 540, 830, r, t, .08 * math.sin(t * 3))
        else:
            oval(c, 600, 900, r * 1.7, r * .95); fillc(c, (.2, .3, .2), .30); [(rr(c, 540 + m * r * .62 - 34, 830 + r * 1.02, 68, 84, 26), fill_stroke(c, EMBER, 13)) for m in (-1, 1)]; oval(c, 540, 830 + r * .52, r * 1.30, r * .82); fill_stroke(c, TEAL, 15); [(c.new_path(), c.arc(540 + m * r * 1.34, 830 + r * .62, r * .27, 0, 2 * math.pi), fill_stroke(c, EMBER, 13)) for m in (-1, 1)]; head(c, 540, 830 - r * .10 * q, r, 'calm' if u < b + .22 else 'shock', look=(0, -.9), halo=True)
    vignette(c, .14)
def s_moon(c, t, u, d):
    """The two craters."""
    SUNNY[0] = 1.0; b = on(end, 7); o = out_back(ramp(u, b - .30, b - .06), 1.4); bl = 1 if b + .18 < u < b + .27 else 0
    dawnsky25(c, t, 1560, (-260, 0))
    with Cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 760, rot=.03 * math.sin(t * 1.1)):
        body25(c, [(540 + dx, y, q) for dx, y, q in ((-330, 1330, 190), (330, 1330, 190), (0, 1370, 250), (-560, 1440, 200), (560, 1440, 200))]); moon25(c, 540, 846, 330, t, open_=clamp(o), look=(0, 1.1), blink=bl, pale=.6, smile=ramp(u, b + .1, b + .4), gold=.10); c.save(); c.translate(540 + 330 * .40, 846 - 330 * .885); c.rotate(.40); gnome25(c, 0, 0, 200, 1, t, 0, 0); c.restore()
    vignette(c, .12)
def s_last(c, t, u, d):
    """Good morning. Then the lightning, and it is the first picture."""
    SUNNY[0] = 1.0; k = u / d; b = ease(ramp(u, .0, .80)); n = ease(ramp(u, d - .46, d - .10))
    with Cam(c, lerp(1.0, 1.04, k), 540, 960):
        morning25(c, t); giant25(c, t, bow=.25 + .75 * b, look=(0, 1.2), blink=1 if .62 < u < .71 else 0); [flat25(c, 540 + m * 356, 1196, 130, 4 + m) for m in ()]; farmhouse25(c, 540, 1190, 300, t, 1, 0, door=1, vane=.4); hero(c, 540, 1232, 130, pack=False, mood='shock', look=(0, -1), hands=((-.24, -.02), (.24, -.02)), face=True); wheat25(c, t, 0, 'dawn', 1600, .6)
    wash(c, (.03, .04, .16), .86 * n); g = ramp(u, d - .10, d)
    if g > .01: wash(c, (.92, .90, 1), g)
    vignette(c, .10)

SHOTS = [(0, s_hook), (hook.at(7) - .08, s_side), (hook.at(10) - .06, s_noup), (call.t0 - .06, s_gnome), (call.at(2) - .06, s_siren), (call.at(7) - .08, s_day), (call.at(10) - .06, s_night), (call.at(13) - .08, s_nobody), (call.at(17) - .08, s_dark), (title.t0 - .10, s_title),
         (left.t0 - .06, s_flash1), (left.at(5) - .06, s_flash2), (good.t0 - .06, s_good), (no.t0 - .06, s_no), (no.at(1) - .06, s_three), (no.at(8) - .08, s_sight), (room.t0 - .06, s_away), (room.at(6) - .08, s_low), (room.at(10) - .08, s_helmet),
         (train.t0 - .06, s_train), (train.at(6) - .12, s_left), (BOOM1 + .32, s_jolt1), (train.at(12) - .10, s_right), (BOOM2 + .26, s_jolt2), (train.at(18) - .08, s_fine), (light.t0 - .06, s_stripes), (light.at(4) - .08, s_beam), (light.at(10) - .10, s_taken), (light.at(12) - .06, s_found),
         (siren.t0 - .06, s_stop), (siren.at(3) - .08, s_clear), (siren.at(8) - .08, s_stay), (sun.t0 - .06, s_sun), (sun.at(5) - .08, s_houses), (sun.at(13) - .08, s_circles), (sun.at(22) - .10, s_each), (one.t0 - .08, s_not), (one.at(4) - .10, s_step), (end.t0 - .08, s_up), (end.at(4) - .14, s_moon), (end.t1 - .02, s_last)]
START = {f.__name__: a for a, f in SHOTS}
STARTS = [a for a, _ in SHOTS] + [TOTAL]
LABEL = {'s_not': 'LAST NIGHT'}
DAY = {'s_sun', 's_houses', 's_circles', 's_each', 's_step', 's_up', 's_moon', 's_last'}

def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; SUNNY[0] = 0.0
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm in LABEL: k = out_back(clamp((t - START[nm]) / .22), 1.5); rrect_(c, 540 - 290, 154, 580, 120, 40, INK, 0); text(c, LABEL[nm], 540, 242, 76 * max(.05, k), SUN_L)
    elif nm != 's_title': night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm in DAY else 0)
    draw_caption(c, CH, t, CAP_Y)

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep25_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
