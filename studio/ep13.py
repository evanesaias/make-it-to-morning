"""Episode 13: the Loop Line. A train dies in a tunnel at nine on the dot, and nobody on board is worried. It is a model railroad: the old man who built it turned the lamp off and went to bed, and in the morning he turns the sun on again.
Nobody ever says so. What gives it away: only one pair of eyes blinks in the dark, the clock always says nine, a newspaper shows through the rock, the call button is paint, the green lights blink, the sun has a chain (also the little one in the night clock, from the first second), and carriage 87 is HO, which is 1:87."""
import sys
from assets_train import *
from assets_camp import bubble

PLAN = [('hook', 0, .36), ('call', .08, .42), ('title', .08, .40), ('stay', .10, .40), ('btn', .12, .72), ('lady', .12, .46), ('blink', .12, 1.20), ('three', .14, 1.00), ('sniff', .12, .66), ('hum', .12, .90), ('sun', .16, .56), ('go', .10, 1.80), ('eye', .12, .74), ('end', .12, 2.0)]
L, TOTAL = timeline('ep13', PLAN)
CH = caption_chunks(L); SAY['maker'] = rgb('9FD8FF')
hook, call, title, stay, btn, lady, blink, three, sniff, hum, sun, go, eye, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and ch['t0'] > hook.at(11) - .10: ch['col'] = EMBER
OUT = hook.at(10) + .06      # the lights go out
CLICK = sun.at(5) + .10      # and on again
TAPS = [call.at(2) - .30, call.at(2) - .13, call.at(4) + .47]      # his finger on the clock, never on a word
M0, M1 = 1260, 1860      # 9:00 PM to 7:00 AM, on the dot both times
minute = clock([(0, 1260), (call.t1, 1260), (title.t0, 1261), (stay.t0, 1263), (stay.t1, 1267), (btn.t0, 1268), (btn.t1, 1270), (lady.t0, 1271), (lady.at(13) - .10, 1272), (lady.t1, 1380), (blink.t0, 1381), (blink.t1 + 1.1, 1383), (three.t0 - .32, 1384), (three.t0 + .06, 1620), (three.t1 + .9, 1623), (sniff.t1, 1627), (hum.t1 + .6, 1634), (sun.t0 - .32, 1636), (sun.t0 + .06, 1859), (CLICK - .02, 1859.4), (CLICK, 1860), (TOTAL, 1861)])
DIM = .50
def dim(c, a, col=(.05, .03, .08)): wash(c, col, a)
def redflash(c, u):
    if 0 < u < .16: wash(c, (1, .2, .2), .26 * (1 - u / .16))
def amber(c, a=1.0, x=540, y=330): glow(c, x, y, 900, rgb('FFB45A'), .20 * a); glow(c, x, y, 380, rgb('FFC97A'), .16 * a)      # one small lamp that runs on a battery
def duo(c, t, k=DIM, out=None, lamp=0.0, dark=.30, x=355, y=830, r=116, sway=0.0, ripple=0.0, jit=0.0, hands=None, lady_=True, over=None, lx=735, tilt_=0.0, **face):
    """He and the lady at their table."""
    carriage(c, t, k, out, lamp, sway=sway); him13(c, x + sway, y, r, t, hands, dark, tilt=tilt_, **face); (fig(c, lx + sway, 830, 116, 'lady', k) if lady_ else None); over(c) if over else None; table(c, t, k, lamp, ripple, sway, True, jit); amber(c, 1 - k) if k < .9 else None
def rock_(k, dx=0.0): return lambda c: rockface(c, *WINX, k, dx)

# ---------------- nine o'clock ----------------
def roll_(t):
    """How far the train has rolled: it stops on 'dies'."""
    a, b = hook.at(2) - .10, hook.at(2) + .42; v = 980
    return v * t if t < a else v * a + v * ((t - a) - (t - a) ** 2 / (2 * (b - a))) if t < b else v * a + v * (b - a) / 2
def windows(lurch=0.0, mood='happy', k=1.0, sad=False, **face):
    def win(c, i, w, h):
        if i == 1: fig(c, w * .24, h * .10, h * .245, 'lady', k); c.save(); c.translate(-w * .22 + lurch * w * .5, h * .10); c.rotate(lurch * .9); bust(c, 0, 0, h * .25, 0, mood=mood, halo=False, **face); c.restore()
        elif i == 0: fig(c, 0, h * .12, h * .27, 'chef', k)
        elif i == 2: fig(c, -w * .22, h * .10, h * .245, 'tourist', k); fig(c, w * .24, h * .10, h * .245, 'granny', k)
        else: fig(c, 0, h * .12, h * .27, 'farmer', k)
    return win
def s_dies(c, t, u, d):
    """Everybody else stays exactly where they are."""
    a, b = hook.at(2) - .10, hook.at(2) + .42; x = roll_(t); lu = ease(ramp(t, a, a + .16)) * (1 - ease(ramp(t, b + .02, b + .34))); mv = 1 - ramp(t, a, b); jy = 5 * noise(t * 7) * mv; fl = 1 if t < b + .15 or int(t * 22) % 3 else .55
    with Cam(c, 1.0 + .05 * u / d, 480, 900, 0, jy + shake(t, b, 13)):
        tunnelwall(c, t, .62, -x); soft(c, 540, 1190, 900, 120, rgb('FFD98A'), .35 * fl); car13(c, 560, 1138, 1560, 1.0, fl, windows(.62 * lu, 'shock' if t > a else 'calm', look=(1, .2)), roll=x / 60, tilt=.012 * lu)
        if a < t < b + .05:
            for wx in (-.395, -.27, .27, .395):
                R = random.Random(int(t * 30) + int(wx * 100)); [line(c, [(560 + wx * 1560 - R.uniform(0, 30), 1128), (560 + wx * 1560 - R.uniform(60, 260), 1128 - R.uniform(0, 110))], R.uniform(4, 9), rgb(R.choice(('FFE08A', 'FFB03A', 'FFFFFF'))), R.uniform(.5, 1)) for _ in range(9)]
    vignette(c, .45)
def s_out(c, t, u, d):
    """Two pairs of eyes. Look which of them blinks."""
    fl = 1 if t < hook.at(9) else (0 if t > OUT else (.35 if int(t * 26) % 2 else 1.0)); q = t - OUT
    with Cam(c, punch(u, .04) + .03 * u / d, 545, 830):
        if fl > .01: duo(c, t, lerp(.35, 1, fl), rock_(lerp(.35, 1, fl)), fl, .4 * (1 - fl), mood='scared' if t > hook.at(8) else 'calm', look=(0, -1.2)); dim(c, .35 * (1 - fl))
        else:
            c.set_source_rgb(.018, .014, .03); c.paint(); bl = 1 if .10 < q < .19 or .27 < q < .36 else 0; eyes_dark(c, 355, 830, 150, (0, 0), bl); eyes_dark(c, 735, 830, 150, (0, 0), 0)
    vignette(c, .4)
def s_noblink(c, t, u, d):
    """The hardest thing in the world."""
    on = ease(ramp(u, .02, .10)); r = 330; x, y = 540 + 3 * math.sin(t * 41), 850; s_ = ease(u / d)
    with Cam(c, 1.0 + .16 * s_, 540, 860):
        c.set_source_rgb(.018, .014, .03); c.paint(); soft(c, 540, 1420, 900, 800, rgb('BFD8FF'), .55 * on)
        c.push_group(); head(c, x, y, r, mood='shock', look=(0, .1), halo=False); g = c.pop_group(); c.set_source(g); c.paint(); c.set_source_rgba(.02, .01, .05, .10 + .90 * (1 - on)); c.mask(g); lgrad(c, 0, y - r * 1.5, 0, y + r, ((0, (.02, .01, .05), .80), (.62, (.02, .01, .05), .10), (1, 'CFE2FF', .16))); c.mask(g)
        w = .5 + .5 * math.sin(t * 34)
        for m in (-1, 1): ex, ey = x + m * r * .36, y + r * .06; [line(c, [(ex + m * r * (.02 + .10 * i), ey + r * .255), (ex + m * r * (.05 + .12 * i), ey + r * (.30 + .012 * w))], 8, rgb('9FE4FF'), .9 * s_) for i in range(2)]; c.new_path(); c.arc(ex - r * .10, ey + r * .14, r * .05, 0, 2 * math.pi); fillc(c, 'DFF4FF', .9 * s_)
    vignette(c, .55)

# ---------------- nobody is worried ----------------
def s_nine(c, t, u, d):
    """He taps the glass. There is no glass."""
    k = ease(u / d); hit = max(math.exp(-((t - q) * 13) ** 2) for q in TAPS)
    with Cam(c, 1.0 + .10 * k, 540, 760, 0, 4 * hit):
        c.rectangle(-60, -60, W + 120, H + 120); lgrad(c, 0, 0, 0, H, ((0, lt(mix(WOOD_, INK, .3), .56)), (.5, lt(WOOD_, .62)), (1, lt(WOOD_D, .5)))); c.fill(); [line(c, [(i * 150 - 40, -60), (i * 150 - 40, H + 60)], 8, lt(WOOD_D, .4), .8) for i in range(9)]; soft(c, 560, 740, 640, 640, rgb('BFD8FF'), .26)
        c.new_path(); c.arc(540, 772, 330, 0, 2 * math.pi); fillc(c, (0, 0, .03), .30); wallclock(c, 540, 750, 320, .86, nums=True); line(c, [(668, 868), (700, 846), (716, 852)], 5, rgb('7A5A3A'), .9)      # a hair of the brush
        hx, hy = 770 - 40 * hit, 1010 - 60 * hit; sleeve(c, (1180, 1640), (hx, hy), 200, 1, lt(TEAL, .9), lt(EMBER, .95))
    vignette(c, .5)
def s_nosig(c, t, u, d):
    """Nothing."""
    k = out_back(ramp(u, 0, .16), 1.3)
    with Cam(c, 1.02 + .05 * u / d, 540, 800):
        rockface(c, -60, -60, W + 120, H + 120, .55, 0, 5); dim(c, .45); soft(c, 540, 760, 760, 760, rgb('9FC4FF'), .35)
        def scr(c):
            c.set_source_rgb(*rgb('1A2350')); c.paint(); text(c, '9:00', 0, -230, 190, PAPER); [(rr(c, -170 + 92 * i, 60 - (56 + 46 * i), 62, 56 + 46 * i, 12), c.set_source_rgba(1, 1, 1, .20), c.fill()) for i in range(4)]; text(c, 'NO SIGNAL', 0, 200, 88, rgb('FF8A7A')); cross_(c, 0, -20, 110, u - .14)
        phone(c, 540, lerp(1300, 770, k), .84, -.03, scr, 1.0); two_hands(c, lerp(1800, 1240, k))
    vignette(c, .45)
def s_aisle(c, t, u, d):
    """One to nine."""
    n_ = 9.9 * ramp(t, call.at(7) - .04, call.at(9) + .62)
    with Cam(c, 1.10 - .08 * ease(u / d), 540, 760): aisle(c, t, .66, 0, num=n_, him=lambda c, x, y, r: shaded(c, lambda c: bust(c, x, y, r, t, mood='calm', look=(1.2, -.6), blink=1 if .7 < u < .8 else 0, halo=False), .2)); amber(c, .8, 540, 420)
    vignette(c, .48)
def s_calm(c, t, u, d):
    """One smile, nine times."""
    k = ease(ramp(u, .0, d * .95)); x0 = lerp(0, -1240, k)
    with Cam(c, 1.0, 540, 800):
        c.rectangle(-60, -60, W + 120, H + 120); lgrad(c, 0, 0, 0, H, ((0, lt(WOOD_, .5)), (.42, lt(WOOD_D, .5)), (.43, lt(GREEN_, .55)), (1, lt(GREEN_, .38)))); c.fill()
        for i, kd in enumerate(('gent', 'granny', 'post', 'kid')): x = 230 + 620 * i + x0; rrect(c, x - 250, 560, 500, 1500, 90, lt(GREEN_, .62), 18, inkk(.7)); rrect(c, x - 190, 540, 380, 150, 40, lt('FBF3E2', .7), 12, inkk(.7)); fig(c, x, 800, 205, kd, .74, 5.6)
        amber(c, .8, 540, 300)
    vignette(c, .45)
def star5(c, x, y, r, col, a=1.0, rot=0.0): c.new_path(); [c.line_to(x + math.cos(-math.pi / 2 + rot + i * math.pi / 5) * r * (1 if i % 2 == 0 else .46), y + math.sin(-math.pi / 2 + rot + i * math.pi / 5) * r * (1 if i % 2 == 0 else .46)) for i in range(10)]; c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fillc(c, col, a)
def night_out(c, t, z=1.0):
    """The mountain at night. The stars are very regular."""
    lgrad(c, 0, 0, 0, 1330, ((0, '0C0F2E'), (.6, '232A66'), (1, '46508F'))); c.rectangle(-300, -300, W + 600, H + 600); c.fill(); R = random.Random(4)
    for r_ in range(9):
        for j in range(7): star5(c, 40 + j * 170 + (85 if r_ % 2 else 0) + R.uniform(-9, 9), 60 + r_ * 104 + R.uniform(-9, 9), 11 + 3 * (j % 2), 'D9F5B0', .55 + .25 * math.sin(t * 2 + r_ * j), R.uniform(-.2, .2))
    c.save(); c.translate(880, 380); glow(c, 0, 0, 260, rgb('D9F5B0'), .35); c.new_path(); c.arc(0, 0, 74, .5, 2 * math.pi - .9); c.curve_to(10, -20, 0, 30, 74 * math.cos(.5), 74 * math.sin(.5)); c.close_path(); fillc(c, 'E8FBC8'); c.restore()
    c.new_path(); c.move_to(-200, 1290); c.curve_to(200, 1240, 800, 1240, W + 200, 1290); c.line_to(W + 200, H + 200); c.line_to(-200, H + 200); c.close_path(); lgrad(c, 0, 1240, 0, H, ((0, lt('5FA04E', .42)), (1, lt('2F5A34', .20)))); c.fill(); [brushtree(c, x, y, s, '3E8F55', .36) for x, y, s in ((60, 1290, 150), (170, 1276, 120), (905, 1284, 140), (1010, 1300, 165), (800, 1268, 110))]; mountain13(c, 500, 1310, 800, .46); soft(c, 736, 1244, 84, 104, (.0, .0, .02), .7); [line(c, [(670, 1316 + d), (W + 60, 1330 + d)], 9, lt('D9DEEC', .5)) for d in (0, 26)]
def s_title(c, t, u, d):
    with Cam(c, 1.06 - .06 * ease(u / d), 540, 1100): night_out(c, t); lgrad(c, 0, 260, 0, 840, ((0, '0C0F2E', 0), (.3, '0C0F2E', .45), (.75, '0C0F2E', .45), (1, '0C0F2E', 0))); c.rectangle(-60, 260, W + 120, 580); c.fill()
    with Cam(c, .97, CX, 540): title_words(c, u, 540)
    vignette(c, .5)

# ---------------- stay on the train ----------------
def s_step(c, t, u, d):
    """One foot out."""
    a = stay.at(6) - .06; out_ = ease(ramp(u, .10, .75)) * (1 - ease(ramp(t, a, a + .16))); g = t - a
    with Cam(c, 1.0 + .06 * ease(u / d), 560, 900, 0, shake(t, a, 13)):
        tunnelwall(c, t, .50, 0, 1262); soft(c, 640, 900, 520, 620, rgb('FFC97A'), .20); k = .62; ink = inkk(k)
        rrect(c, -300, 372, 860, 760, 26, lt(WINE, k), 20, ink); c.rectangle(-300, 470, 850, 330); fillc(c, lt(CREAM_, k)); [line(c, [(-300, yy), (552, yy)], 14, lt(GOLD_, k)) for yy in (466, 806)]; rrect(c, -320, 300, 910, 92, 36, lt('4A4F72', k), 18, ink); text(c, '87', 90, 960, 120, lt(GOLD_, k))
        rrect(c, 268, 452, 262, 640, 16, lt('3A2A36', k), 18, ink); c.save(); c.rectangle(278, 462, 242, 620); c.clip(); lgrad(c, 0, 452, 0, 1092, ((0, lt('C98C58', .8)), (1, lt('8A5438', .55)))); c.paint(); c.restore(); rrect(c, 240, 1086, 372, 34, 10, lt('8890AC', k), 14, ink); rrect(c, 420, 1150, 210, 28, 8, lt('8890AC', k), 12, ink); [line(c, [(x, 1118), (x, 1152)], 12, ink) for x in (450, 600)]
        lean = .22 * out_ - .16 * ease(ramp(t, a, a + .2)); shaded(c, lambda c: hero(c, 430, 1088, 520, feet=((-.07, 0), (lerp(.08, .30, out_), .22 * out_)), hands=((-.13, .16), (lerp(.16, .27, out_), lerp(.18, -.02, out_))) if g < 0 else ((-.24, -.02), (.20, -.10)), lean=lean, mood='calm' if g < 0 else 'shock', look=(1, .9)), .16); cross_(c, 742, 1010, 116, g)
    redflash(c, g); vignette(c, .45)
def s_rails(c, t, u, d):
    """Which one? That one."""
    a = stay.at(12) - .04; b = stay.at(13) + .02; z_ = stay.at(14) + .08; live = ease(ramp(t, a, a + .12)); k = out_back((t - b) / .28, 1.7)
    with Cam(c, 1.0 + .06 * ease(u / d), 520, 900, 0, shake(t, z_, 15)):
        f = rails(c, t, .60, live * (1 + .4 * math.exp(-((t - z_) * 6) ** 2)))
        if t < a: [(text(c, '?', f(X, .30)[0], f(X, .30)[1] - 46 - 34 * abs(math.sin(t * 7 + i)), 150 * out_back((u - .18 * i) / .24, 1.6), SUN, stroke=18) if u > .18 * i else None) for i, X in enumerate((-.52, .52, 1.18))]
        rx, ry = f(1.18, .26); v = ramp(t, stay.at(13) + .55, z_); burn = ramp(t, z_, z_ + .1)
        if t > stay.at(13) + .50 and t < z_ + .55: ticket(c, lerp(860, rx, v) + 60 * math.sin(v * 7) * (1 - v), lerp(560, ry - 26, v) - 90 * ease(ramp(t, z_, z_ + .3)), 260, .5 * math.sin(v * 9) + .1, burn, .95)
        if 0 < t - z_ < .30: [bolt(c, rx, ry, rx + 260 * math.cos(q), ry - 60 + 260 * math.sin(q), int(t * 30) + i, 11) for i, q in enumerate((-2.6, -2.0, -1.3, -.6, .2))]; glow(c, rx, ry, 620, rgb('CFEBFF'), .9 * (1 - (t - z_) / .30))
        if t > z_ + .10: [puff(c, rx + 26 * math.sin(i * 2 + t * 3), ry - 90 - 260 * ((t * .9 + i / 6) % 1), 26 + 46 * ((t * .9 + i / 6) % 1), rgb('9A94A6'), .5 * (1 - (t * .9 + i / 6) % 1)) for i in range(6)]
    if k > .05: text(c, '750 VOLTS', 540, 430, 158 * max(.05, k), rgb('BFE6FF') if int(t * 14) % 3 else (1, 1, 1), stroke=22)
    wash(c, (.85, .95, 1), .55 * math.exp(-((t - z_ - .02) * 16) ** 2)); vignette(c, .5)
def s_moving(c, t, u, d):
    """Even the sign is leaving."""
    a = stay.at(17) - .06; go_ = ramp(t, a, a + 1.25); near = math.exp(-((t - a - .75) * 2.6) ** 2)
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 800, 0, 9 * noise(t * 13) * near):
        rockface(c, -80, -80, W + 160, H + 160, .62, 0, 9, False); dim(c, .20); sx = lerp(-900, 1900, go_); lgrad(c, sx - 520, 0, sx + 520, 0, ((0, 'FFE9B0', 0), (.5, 'FFE9B0', .55 * near), (1, 'FFE9B0', 0))); c.paint(); soft(c, 540, 780, 560, 560, rgb('FFE9B0'), .22); rrect(c, 520, 780, 40, 900, 8, lt('8890AC', .6), 12, inkk(.6)); warnsign(c, 540, 770, 360, t, go_, .92)
    vignette(c, .5)

# ---------------- the button ----------------
def s_button(c, t, u, d):
    """At last, something useful."""
    k = ease(ramp(u, 0, .55)); x, y = lerp(980, 540, k), lerp(420, 760, k)
    with Cam(c, 1.0 + .12 * ease(u / d), 540, 760):
        c.rectangle(-60, -60, W + 120, H + 120); lgrad(c, 0, 0, 0, H, ((0, lt(mix(WOOD_, INK, .3), .6)), (.5, lt(WOOD_, .7)), (1, lt(WOOD_D, .5)))); c.fill(); [line(c, [(i * 150 - 40, -60), (i * 150 - 40, H + 60)], 8, lt(WOOD_D, .4), .8) for i in range(9)]; callpanel(c, 540, 760, 560, .92); q = ease(ramp(t, btn.at(7), btn.at(8))); hx, hy = lerp(1240, 840, q), lerp(1500, 1190, q); sleeve(c, (1240, 1760), (hx, hy), 200, 1)
        spot(c, x, y, 520, .66, .45, (.03, .02, .06), .10)
    vignette(c, .5)
def s_press(c, t, u, d):
    """It comes off on his mitten."""
    a = btn.at(9) + .02; b = btn.at(12) - .02; pr = ease(ramp(t, a - .12, a)); rl = ease(ramp(t, b, b + .38)); bx, by = 540, 760 + .30 * 760; sm = rl; hx, hy = lerp(760, bx + 40, pr) + 330 * rl, lerp(1190, by + 26, pr) + 60 * rl
    with Cam(c, 1.0 + .05 * u / d, 540, 900, 0, shake(t, a, 7)):
        c.rectangle(-60, -60, W + 120, H + 120); c.set_source_rgb(*lt(WOOD_, .7)); c.fill(); [line(c, [(i * 210 - 90, -60), (i * 210 - 90, H + 60)], 10, lt(WOOD_D, .5), .8) for i in range(7)]; callpanel(c, 540, 760, 760, .95, smear=sm); sleeve(c, (1290, 1780), (hx, hy), 250, 1)
        if rl > .02: R = random.Random(2); [(oval(c, hx - 44 + R.uniform(-34, 26), hy - 14 + R.uniform(-44, 40), R.uniform(12, 30), R.uniform(9, 20), R.uniform(-1, 1)), fillc(c, 'E8283C', min(1, rl * 2))) for _ in range(9)]; [(c.new_path(), c.arc(hx - 30 + 26 * i, hy + 84 + 120 * ((t * 1.3 + i * .4) % 1), 11, 0, 2 * math.pi), fillc(c, 'E8283C', rl * (1 - (t * 1.3 + i * .4) % 1))) for i in range(3)]
        dim(c, .10); soft(c, 540, 860, 760, 760, rgb('FFF0D0'), .10)
    vignette(c, .45)

# ---------------- the lady ----------------
def s_ask(c, t, u, d):
    """Excuse me."""
    a = lady.at(8) - .04; k = out_back((t - lady.at(1)) / .28, 1.5)
    def ov(c):
        if k > .05:
            with Cam(c, max(.02, k), 420, 700): bubble(c, 330, 560, 330, 210, (400, 712), 60); wallclock(c, 262, 560, 62, 1.0); text(c, '?', 400, 606, 150, EMBER)
    with Cam(c, 1.04 + .06 * ease(u / d), 560, 860): duo(c, t, DIM + .06, rock_(.55), x=355 + 26 * ease(ramp(u, 0, .4)), mood='calm', look=(1.3, -.1), tilt_=.08, talk=.5 + .5 * math.sin(t * 17) if lady.at(1) < t < lady.at(9) + .3 else 0, hands=((-1.25, 3.0), (1.55, 2.0)), over=ov)
    vignette(c, .48)
def s_smile(c, t, u, d):
    """What a nice smile."""
    with Cam(c, 1.0 + .30 * ease(u / d), 540, 830):
        c.rectangle(-60, -60, W + 120, H + 120); lgrad(c, 0, 0, 0, H, ((0, lt(WOOD_, .55)), (.5, lt(WOOD_D, .5)), (.51, lt(GREEN_, .6)), (1, lt(GREEN_, .4)))); c.fill(); rrect(c, 90, 640, 900, 1500, 120, lt(GREEN_, .62), 22, inkk(.7)); fig(c, 540, 830, 290, 'lady', .86, 5.0, paint=.6); amber(c, .7, 540, 300)
    vignette(c, .5)
def s_two(c, t, u, d):
    """Two hours in two seconds. One of them does not notice."""
    a, b = lady.at(13) - .08, lady.t1 + .42; i = min(4, int((t - a) / (b - a) * 5)); v = ((t - a) / (b - a) * 5) % 1; P_ = (dict(mood='calm', look=(1.3, 0), hands=((-1.2, 3.0), (.62, 1.15)), tilt_=.10), dict(mood='tired', look=(.6, .6), hands=((-1.5, -.9), (1.35, -1.1)), tilt_=-.06, talk=1.0), dict(mood='calm', blink=1, hands=((-1.2, 3.0), (1.2, 3.0)), tilt_=.42, y=868), dict(mood='smug', look=(1.4, 0), hands=((-1.2, 3.0), (2.05, -.35 + .25 * math.sin(t * 25))), x=392), dict(mood='shock', look=(1.3, 0), x=455, tilt_=.10, hands=((-1.2, 3.0), (1.0, 3.0))))[i]
    def ov(c):
        if i == 2: [text(c, 'Z', 250 - 44 * j, 660 - 74 * j - 20 * v, 70 + 16 * j, PAPER, stroke=10) for j in range(3)]
    with Cam(c, 1.10 + .012 * i, 560, 860, 0, 0): duo(c, t, DIM + .06, rock_(.55), over=ov, **P_)
    wash(c, (.02, .01, .04), .75 * max(0, 1 - v / .16) if i else 0); vignette(c, .48)
def s_notice(c, t, u, d):
    """Wait."""
    k = ease(ramp(t, blink.at(4) - .1, blink.at(4) + .5)); r = 210
    with Cam(c, 1.0 + .10 * ease(u / d), 540, 840):
        c.rectangle(-60, -60, W + 120, H + 120); lgrad(c, 0, 0, 0, H, ((0, lt(WOOD_, .34)), (1, lt(WOOD_D, .22)))); c.fill()
        for x, y, r_, kd in ((130, 640, 92, 'gent'), (330, 600, 74, 'chef'), (770, 596, 76, 'farmer'), (965, 640, 94, 'granny')): fig(c, x, y, r_, kd, .36, 6)
        dim(c, .30); him13(c, 540, 850, r, t, ((-1.3, 3.2), (1.3, 3.2)), .10, mood='calm' if k < .3 else 'shock', look=(lerp(1.4, -1.4, k), lerp(0, -.2, k)), blink=1 if .30 < u < .40 or .52 < u < .62 else 0, halo=False)
    vignette(c, .55)
def s_stare(c, t, u, d):
    """Go on. Wait for it."""
    with Cam(c, 1.0 + .26 * ease(u / d) ** 1.2, 600, 620): aisle(c, t, .60, 0, him=lambda c, x, y, r: shaded(c, lambda c: bust(c, x, y, r, t, mood='shock', look=(1.2, -.8), blink=1 if (t * .9) % 1 < .10 else 0, halo=False), .2)); amber(c, .7, 540, 420)
    vignette(c, .55)
def s_painteye(c, t, u, d):
    """Black paint, one dot of white, one hair of the brush. And he is in it."""
    z = 1.0 + .12 * ease(u / d)
    with Cam(c, z, 540, 800):
        c.rectangle(-60, -60, W + 120, H + 120); lgrad(c, 0, 0, 0, H, ((0, lt('F6CBA8', .80)), (1, lt('E0A47E', .62)))); c.fill(); R = random.Random(7); [line(c, [(R.uniform(-100, W), y := R.uniform(0, H)), (R.uniform(300, W + 200), y + R.uniform(-30, 30))], R.uniform(5, 14), (1, 1, 1), R.uniform(.03, .10)) for _ in range(46)]
        c.new_path(); c.arc(540, 900, 560, 1.25 * math.pi, 1.75 * math.pi); c.set_source_rgb(*lt('6B3A2E', .8)); c.set_line_width(70); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); P_ = [(540 + 262 * math.cos(a_) * (1 + .018 * math.sin(a_ * 9)), 800 + 340 * math.sin(a_) * (1 + .015 * math.sin(a_ * 7 + 1))) for a_ in [i * 2 * math.pi / 60 for i in range(60)]]; poly(c, P_); fillc(c, '0B0A12'); [line(c, [(540 + 240 * math.cos(a_), 800 + 320 * math.sin(a_)), (540 + 275 * math.cos(a_ + .05), 800 + 362 * math.sin(a_ + .05))], 9, rgb('0B0A12')) for a_ in (.4, .9, 1.7, 2.6, 3.9, 5.2)]
        c.save(); oval(c, 540, 800, 250, 326); c.clip(); lgrad(c, 0, 480, 0, 1120, ((0, (1, 1, 1), .16), (.5, (1, 1, 1), .02), (1, (1, .8, .6), .10))); c.paint(); c.push_group(); c.save(); c.translate(560, 890); c.scale(.62, .62); bust(c, 0, 0, 150, t, mood='shock', blink=1 if .46 < u < .56 else 0, halo=False); c.restore(); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(.60); c.restore()
        oval(c, 440, 660, 66, 86, -.3); fillc(c, (1, 1, 1), .96); line(c, [(690, 1010), (742, 960), (800, 948), (850, 966)], 9, rgb('6A4A2E')); line(c, [(690, 1010), (742, 960), (800, 948), (850, 966)], 3, rgb('B08A5E'))
    vignette(c, .5)

# ---------------- two green lights ----------------
def s_lights(c, t, u, d):
    """Somebody is coming."""
    k = ease(u / d); r = lerp(9, 17, k)
    with Cam(c, 1.0 + .16 * k, 540, 800):
        tunnel(c, t, .36, light=(rgb('7CFF6B'), .16 * k)); cat_lights(c, 540 + 5 * math.sin(t * 1.3), 806 + 4 * math.sin(t * 1.9), r, r * 4.6); cabframe(c, .42)
    shaded(c, lambda c: head(c, 330, 1390 - 40 * ease(ramp(t, three.at(3), three.at(5))), 210, face=False, halo=False), .55); vignette(c, .55)
def s_finally(c, t, u, d):
    """He hugs her. She does not mind."""
    j = 22 * abs(math.sin(t * 9)); a = three.at(12) - .08; hug = ease(ramp(t, a, a + .22))
    with Cam(c, punch(u, .05) + .05 * u / d, 545, 850): duo(c, t, DIM + .10, rock_(.6), x=lerp(355, 560, hug), y=830 - j * (1 - hug), dark=.16, mood='happy', look=(0, 0), tilt_=.16 * hug, hands=((-1.5, -1.3), (1.4, -1.3)) if hug < .5 else ((2.35, 1.5), (2.2, 1.9)), ripple=.6)
    vignette(c, .45)
def s_theyblink(c, t, u, d):
    """Trains do not do that."""
    b = three.at(17) - .02; q = t - b; lid = ease(ramp(q, 0, .12)) * (1 - ease(ramp(q, .24, .40))); b2 = q - 1.02; lid = max(lid, ease(ramp(b2, 0, .10)) * (1 - ease(ramp(b2, .18, .30)))); s_ = ease(ramp(q, .24, .42)); k = ease(ramp(q, .30, 1.3)); r = lerp(26, 62, k)
    with Cam(c, 1.0 + .10 * u / d, 540, 800, 0, 0):
        tunnel(c, t, .34 * (1 - .6 * s_), light=(rgb('7CFF6B'), .24)); soft(c, 540, 830, r * 7.5, r * 6.5, (.01, .01, .02), .85 * s_); cat_lights(c, 540, 800, r, r * 3.4, lid, s_); cabframe(c, .40)
    shaded(c, lambda c: head(c, 330, 1350, 210, face=False, halo=False, tilt=-.04 * s_), .55); vignette(c, .6)

# ---------------- something huge ----------------
def s_nose(c, t, u, d):
    """Snff. Snff. Snff."""
    sn = [ramp(u, .12 + .52 * i, .26 + .52 * i) * (1 - ramp(u, .30 + .52 * i, .52 + .52 * i)) for i in range(4)]; S_ = max(sn); up = ease(ramp(u, -.2, .30)); x, y, w, h = WINX
    def o(c): rockface(c, x, y, w, h, .3); c.save(); c.translate(0, lerp(420, 0, up)); cat_nose(c, 560, 610, 720, t, .60, S_); c.restore(); fog(c, 560, 700, 200, max(0, .9 - 1.1 * ((u - .26) % .52)) if u > .26 else 0)
    with Cam(c, 1.0 + .08 * ease(u / d), 545, 760, 0, 3 * S_): duo(c, t, DIM + .04, o, x=330, mood='shock', look=(.8, -1.4), hands=((-1.02, .62), (1.02, .62)), bends=(-1, 1), jit=1.0 * S_, ripple=.8, dark=.24)
    vignette(c, .5)
def s_tap(c, t, u, d):
    """Tap. Tap."""
    t1, t2 = sniff.at(10) - .02, sniff.at(11) - .02; pr = lambda q: ease(ramp(t, q - .20, q)) * (1 - ease(ramp(t, q + .10, q + .42))); p = max(pr(t1), pr(t2)); lift = 330 * (1 - p); ro = shake(t, t1, .035, 4.5, 15) + shake(t, t2, .060, 4.0, 14); lu = -.7 * (math.exp(-((t - t1 - .16) * 5) ** 2)) + .95 * math.exp(-((t - t2 - .18) * 4) ** 2)
    with Cam(c, 1.0 + .04 * u / d, 540, 900, 0, shake(t, t1, 14) + shake(t, t2, 24)):
        tunnelwall(c, t, .42, 200); c.save(); c.translate(540, 1138); c.rotate(ro); c.translate(-540, -1138); car13(c, 560 + 900 * ro, 1138, 1560, .60, [.10, .30, .10, .10], windows(lu, 'shock', .66, look=(0, -1.4))); c.restore(); paw(c, 640, 552 - lift + 20 * p, 330, .10 - .10 * p, .74, 1.0 - p * .6, 4.2)
        for q in (t1, t2): [line(c, [(640 + 200 * math.cos(a_), 540 + 90 * math.sin(a_)), (640 + 270 * math.cos(a_), 540 + 130 * math.sin(a_))], 12, PAPER, 1 - (t - q) / .25) for a_ in (-2.8, -2.4, -.7, -.3)] if 0 < t - q < .25 else None
    vignette(c, .55)
def s_fur(c, t, u, d):
    """The window goes dark, and warm."""
    a = hum.at(2) - .10; dn = ease(ramp(t, a, a + .62)); br = math.sin(t * 2.3); x, y, w, h = WINX
    def o(c): rockface(c, x, y, w, h, .3, news=False); furwall(c, x, y - (h + 90) * (1 - dn), w, h + 60, t, .74, br)
    with Cam(c, 1.0 + .06 * ease(u / d), 545, 800, 0, shake(t, a + .5, 14)): duo(c, t, DIM + .06, o, x=350, sway=8 * br * dn * .3, mood='scared' if t < hum.at(5) else 'shock', look=(.8, -1.3), ripple=1.0, jit=.6, dark=.22)
    vignette(c, .5)
def s_hum(c, t, u, d):
    """Rrrrrrrr."""
    br = math.sin(t * 2.3); x, y, w, h = WINX; j = 5 * math.sin(t * 157)
    def o(c): furwall(c, x, y - 30, w, h + 60, t, .74, br)
    def ov(c): [(c.save(), c.translate(lerp(250, 900, ((i * .29 + .05) % 1)) + 26 * math.sin(t * 3 + i), 800 - 520 * ((t * .42 + i * .23) % 1)), c.rotate(.2 * math.sin(i * 2 + t)), c.push_group(), text(c, 'R', j * .5, 0, 90 + 22 * (i % 3), SUN, stroke=13), c.pop_group_to_source(), c.paint_with_alpha(math.sin(math.pi * ((t * .42 + i * .23) % 1)) ** .7), c.restore()) for i in range(7)]
    with Cam(c, 1.22 + .06 * ease(u / d), 470, 900, j * .5, 2.5 * math.sin(t * 131)): duo(c, t, DIM + .08, o, x=350 + j * .4, mood='scared' if u < 1.5 else 'tired', look=(0, -.2), ripple=1.0, jit=1.2, over=ov, dark=.18, blink=1 if 1.9 < u < 2.02 else 0)
    vignette(c, .5)

# ---------------- the sun ----------------
def s_dawn(c, t, u, d):
    """Not slowly, the way it usually does."""
    on = 1.0 if t >= CLICK else 0.0; q = t - CLICK; sw = .9 * math.exp(-q * 2.2) * math.sin(q * 9) if on else 0
    with Cam(c, 1.0 + .10 * ease(u / d) + .05 * on * (1 - ease(ramp(q, 0, .3))), 540, 800):
        tunnel(c, t, .20 + .62 * on, light=None); r = 60
        if on: c.new_path(); c.move_to(540 - r, 800 + r * 1.15); c.line_to(540 - r, 800); c.arc(540, 800, r, math.pi, 2 * math.pi); c.line_to(540 + r, 800 + r * 1.15); c.close_path(); fillc(c, 'BFE4FF'); soft(c, 540, 800, 620, 620, rgb('FFE7A8'), .85); c.new_path(); c.arc(540, 790, 34, 0, 2 * math.pi); fillc(c, 'FFF9E0'); glow(c, 540, 790, 240, rgb('FFF6D0'), .95); [poly(c, [(540, 800), (540 + 2200 * math.cos(a_ + t * .1), 800 + 2200 * math.sin(a_ + t * .1)), (540 + 2200 * math.cos(a_ + .11 + t * .1), 800 + 2200 * math.sin(a_ + .11 + t * .1))]) or fillc(c, 'FFF0BE', .10) for a_ in [i * math.pi / 7 for i in range(14)]]
        cabframe(c, .40 + .55 * on)
    bl = 1 if on and q < .12 else 0; him = lambda c: bust(c, 330, 1230 if on else 1300, 170, t, hands=((-1.2, 3), (1.25, .9)) if not on else ((-1.5, -.9), (1.5, -1.0)), mood='tired' if not on else 'happy', look=(.8, -.6), blink=1 if not on else 0); shaded(c, him, .58 * (1 - on)); wash(c, (1, .97, .86), .85 * max(0, 1 - q / .22) if on else 0); vignette(c, .5 - .2 * on)
def s_click(c, t, u, d):
    """The sun, from closer."""
    a = sun.at(7) - .04; pull = math.exp(-((t - a - .03) * 9) ** 2); r = 215; x, y = 540, 720; q = t - CLICK
    with Cam(c, 1.10 - .08 * ease(u / d), 540, 760, 0, 5 * pull):
        lgrad(c, 0, 0, 0, H, ((0, '6FB8E8'), (.6, 'BFE4FF'), (1, 'FFF1CE'))); c.rectangle(-80, -80, W + 160, H + 160); c.fill(); R = random.Random(9); [line(c, [(x0 := R.uniform(-200, W), y0 := R.uniform(0, H)), (x0 + R.uniform(260, 620), y0 + R.uniform(-22, 22))], R.uniform(10, 26), (1, 1, 1), R.uniform(.05, .13)) for _ in range(40)]      # a sky with brush strokes in it
        [(c.save(), c.translate(cx, cy), [(oval(c, dx, dy, w, h), fillc(c, (1, 1, 1), .92)) for dx, dy, w, h in ((0, 0, 150, 46), (-70, -26, 74, 52), (40, -40, 88, 66))], c.restore()) for cx, cy in ((190, 1080), (930, 980), (120, 430))]
        glow(c, x, y, 900, rgb('FFE08A'), .75); [(c.save(), c.translate(x, y), c.rotate(i * math.pi / 4), rr(c, -30, -r * 1.72 - 14 * pull, 60, 110, 30), fill_stroke(c, SUN, 16), c.restore()) for i in range(8)]; c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, mix(SUN, (1, 1, .9), .55), 18); glow(c, x, y, r * 1.0, (1, 1, .94), .9); beadchain(c, x + 118, y + r * .84, 300 + 70 * pull, 13, .34 * math.sin(q * 5.2) * math.exp(-q * .5))
    vignette(c, .28)

# ---------------- it moves ----------------
def s_go(c, t, u, d):
    """All aboard."""
    a = go.at(3) - .06; q = max(0, t - a); x = 260 * q * q + 40 * q; on = 1 if t > a - .05 or int(t * 24) % 2 else .3; j = 5 * noise(t * 8) * min(1, q * 2)
    with Cam(c, 1.0 + .04 * u / d, 540, 900, 0, j + shake(t, a, 12)):
        tunnelwall(c, t, .92, -x * 1.6); lgrad(c, W + 200, 0, 200, 0, ((0, 'FFE7A8', .85), (1, 'FFE7A8', 0))); c.rectangle(-400, -400, W + 800, H + 800); c.fill(); car13(c, 540, 1138, 1560, 1.0, on, windows(.06 * math.sin(t * 13), 'happy', 1.0, hands=((-1.6, -1.2), (1.6, -1.2))), roll=x / 40, tilt=-.010 * min(1, q * 4))
    vignette(c, .35)
def s_world(c, t, u, d):
    """The whole Loop Line."""
    a = go.at(6) - .08; k = ease(ramp(u, .12, 1.25)); z = math.exp(lerp(math.log(3.1), 0, k)); g = 250 + 330 * (u / d); px, py = lerp(600, 540, k), lerp(1216, 900, k); sw = .05 * math.sin(t * 5)
    with Cam(c, z, px, py, lerp(0, 0, k), lerp(-330, 0, k)):
        blit(c, basement(c), -200, -120); c.rectangle(-300, 1300, W + 600, 1200); fillc(c, '3A4A66'); glow(c, 250, 460, 900, rgb('FFE7A8'), .50); maker(c, 690, 600, 172, t, look=(-.9, 1.1), smile=1, hands=((-1.98, .16), None), bends=(-1, -1), blink=1 if 1.5 < u < 1.6 else 0); bulbsun(c, 258, 470, 58, t, 1.0, 0); layout13(c, t, g, 1.0, ear=1.0 if 1.2 < u < 1.7 else 0)
        rrect(c, -120, 1322, W + 240, 128, 6, WOOD_, 14); rrect(c, 330, 1352, 420, 68, 10, GOLD_, 8); text(c, 'THE LOOP LINE  1:87', 540, 1398, 40, INK); c.rectangle(-300, 1456, W + 600, 900); lgrad(c, 0, 1456, 0, H, ((0, '2C2438'), (1, '14101E'))); c.fill(); [rrect(c, x, 1450, 70, 900, 6, WOOD_D, 14) for x in (20, 990)]
    vignette(c, .32)

# ---------------- the eye ----------------
def s_eye(c, t, u, d):
    """Do not. Blink."""
    a = eye.at(2) - .06; up = out_back(ramp(t, a, a + .55), 1.1); fr = t > eye.at(4) - .05; x, y, w, h = WINX
    def o(c):
        lgrad(c, 0, y, 0, y + h, ((0, '8FB4D0'), (1, 'C9DCE8'))); c.rectangle(x, y, w, h); c.fill(); rrect(c, x + 60, y + 90, 700, 26, 6, WOOD_, 8); [rrect(c, x + 90 + 96 * i, y + 18, 64, 72, 10, rgb(v), 7) for i, v in enumerate(('E8503A', '3E8AD0', 'F2BE4A', '4FAE6A', 'B4539A', '2FA7A0'))]
        if up > .02: c.save(); c.translate(0, 560 * (1 - up)); giant_eye(c, 540, 640, 258, t, (lerp(.9, -.75, ease(ramp(t, eye.at(4), eye.at(6)))), .5)); c.new_path(); c.arc(540, 640, 470, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(96); c.stroke_preserve(); c.set_source_rgb(*GOLD_); c.set_line_width(66); c.stroke(); c.restore()
    with Cam(c, 1.0 + .07 * ease(u / d), 545, 720, 0, 0): duo(c, t, 1.0, o, 0, 0, mood='happy' if not fr else 'shock', look=(0, 0) if not fr else (.8, -1.3), hands=((-1.6, -1.2), (1.6, -1.2)) if not fr else ((-1.5, .1), (1.5, .1)), halo=False)
    vignette(c, .36)
def painted_him(c, x, y, r, t, blink=0.0, strain=0.0, k=1.0):
    """He does what the others do."""
    bust(c, x, y, r, t, hands=((-.42, 3.2), (.42, 3.2)), mood='calm', look=(0, 0), blink=blink, halo=False); lw = r * .115
    if blink < .5:
        c.save(); c.translate(x + 2.2 * strain * math.sin(t * 47), y)
        for m in (-1, 1): c.new_path(); c.arc(m * r * .36, r * .06, r * .215, 0, 2 * math.pi); fill_stroke(c, (1, 1, 1), lw * .6); c.new_path(); c.arc(m * r * .36, r * .06, r * .115, 0, 2 * math.pi); fillc(c, INK); c.new_path(); c.arc(m * r * .36 - r * .04, r * .02, r * .035, 0, 2 * math.pi); fillc(c, (1, 1, 1)); [line(c, [(m * r * .36 + r * (-.15 + .15 * j), r * .30), (m * r * .36 + r * (-.15 + .15 * j) * 1.05, r * .345)], r * .018, rgb('E8707A'), strain) for j in range(3)] if strain > .1 else None
        c.restore()
    c.save(); c.translate(x, y); c.new_path(); c.arc(0, r * .30, r * .30, .12 * math.pi, .88 * math.pi); skin = mix(MOON, GOLD, SUNNY[0]); c.set_source_rgb(*skin); c.set_line_width(lw * 2.0); c.stroke(); c.new_path(); c.arc(0, r * .24, r * .40, .15 * math.pi, .85 * math.pi); c.set_source_rgb(*INK); c.set_line_width(lw * .85); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
def inlens(c, t, z, blink=0.0, strain=0.0, x=540, y=760):
    """The window of carriage 87, a hundred times bigger."""
    c.save(); c.translate(x, y); c.scale(z, z); c.translate(-545, -800); carriage_out(c); c.save(); rr(c, 150, 520, 790, 560, 50); c.clip(); lgrad(c, 0, 520, 0, 1080, ((0, 'E9B878'), (1, 'C98C58'))); c.paint(); rrect(c, 120, 900, 860, 400, 60, GREEN_, 16); painted_him(c, 360, 830, 118, t, blink, strain); fig(c, 730, 830, 118, 'lady', 1.0); lgrad(c, 150, 520, 940, 1080, ((0, (1, 1, 1), .34), (.3, (1, 1, 1), .02), (.45, (1, 1, 1), .16), (.6, (1, 1, 1), 0))); c.paint(); c.restore(); rr(c, 150, 520, 790, 560, 50); c.set_source_rgb(*INK); c.set_line_width(22); c.stroke(); c.restore()
def carriage_out(c): c.rectangle(-900, -900, 3000, 3600); fillc(c, CREAM_); c.rectangle(-900, 1160, 3000, 900); fillc(c, WINE); c.rectangle(-900, 1142, 3000, 24); fillc(c, GOLD_); c.rectangle(-900, 430, 3000, 24); fillc(c, GOLD_); c.rectangle(-900, -900, 3000, 1270); fillc(c, '4A4F72'); text(c, 'LOOP LINE', 545, 1330, 150, GOLD_)
def s_lens(c, t, u, d):
    """From where he stands."""
    k = out_back(ramp(u, -.1, .30), 1.1); bl = 1 if end.at(0) + .72 < t < end.at(0) + .86 else 0
    with Cam(c, 1.0 + .05 * ease(u / d), 520, 760):
        lgrad(c, 0, 0, 0, H, ((0, '9CCB6A'), (1, '5FA04E'))); c.rectangle(-60, -60, W + 120, H + 120); c.fill(); R = random.Random(8); [(oval(c, R.uniform(-60, W + 60), R.uniform(0, H), R.uniform(5, 16), R.uniform(3, 7)), fillc(c, ('7FB85A', 'B9DC7E', '4E8A44')[i % 3], .8)) for i in range(150)]; [brushtree(c, x, y, s, v) for x, y, s, v in ((90, 420, 230, '3E8F55'), (980, 380, 200, '2F7A4E'), (60, 1530, 260, '2F7A4E'), (940, 1690, 240, '3E8F55'))]
        c.save(); c.translate(540, 1010); c.rotate(-.05); c.rectangle(-900, -8, 1800, 60); fillc(c, '8A7E72'); [rrect(c, -880 + 70 * i, -2, 40, 48, 4, rgb('7A4E36'), 6) for i in range(26)]; [line(c, [(-900, yy), (900, yy)], 9, rgb('D9DEEC')) for yy in (8, 36)]; c.restore(); car13(c, 520, 1022, 1180, 1.0, 1.0, windows(0, 'happy'), rot=-.05); car13(c, 1700, 965, 1180, 1.0, 1.0, windows(0, 'happy'), rot=-.05); x, y = lerp(1300, 520, k), lerp(1500, 760, k); magnifier(c, x, y, 372, lambda c: inlens(c, t, .95, bl, .3, x, y), .62)
    vignette(c, .34)
def s_frozen(c, t, u, d):
    """He is doing so well."""
    fin_ = TOTAL - .16; st_ = ramp(u, .2, d - .3); z = lerp(1.75, 2.35, ease(u / d)); lid = ramp(t, TOTAL - .20, TOTAL - .05); r = 118
    c.save(); c.translate(540, 800); c.scale(z, z); c.translate(-lerp(470, 372, ease(u / d)), -822); inlens(c, t, 1.0, 0, st_, 545, 800)
    if st_ > .1: v = (u * .55) % 1; drop13(c, 360 - 100 - 8 * math.sin(v * 3), 812 + 96 * v, 13, min(1, st_ * 2) * (1 - v ** 4))
    c.restore(); g = cairo.RadialGradient(540, 800, 420, 540, 800, 1150); g.add_color_stop_rgba(0, 0, .02, .08, 0); g.add_color_stop_rgba(1, 0, .02, .08, .55); c.set_source(g); c.paint()
    if lid > 0: h = 1000 * ease(lid); c.rectangle(-10, -10, W + 20, h * .84); c.rectangle(-10, H - h + 10, W + 20, h + 20); c.set_source_rgb(.016, .012, .03); c.fill()
    vignette(c, .34)
def drop13(c, x, y, r, a): c.new_path(); c.move_to(x, y - r * 1.5); c.curve_to(x + r * .9, y - r * .2, x + r, y + r * .2, x + r, y + r * .25); c.arc(x, y + r * .25, r, 0, math.pi); c.curve_to(x - r, y + r * .2, x - r * .9, y - r * .2, x, y - r * 1.5); c.close_path(); c.set_source_rgba(*rgb('9FE4FF'), a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(r * .3); c.stroke()

SHOTS = [(0, s_dies), (hook.at(6) - .08, s_out), (hook.at(11) - .08, s_noblink), (call.t0 - .08, s_nine), (call.at(5) - .08, s_nosig), (call.at(7) - .08, s_aisle), (call.at(10) - .08, s_calm), (title.t0 - .06, s_title), (stay.t0 - .08, s_step), (stay.at(7) - .10, s_rails), (stay.at(15) - .08, s_moving),
         (btn.t0 - .08, s_button), (btn.at(8) - .12, s_press), (lady.t0 - .08, s_ask), (lady.at(10) - .08, s_smile), (lady.at(13) - .08, s_two), (blink.t0 - .08, s_notice), (blink.at(5) - .10, s_stare), (blink.t1 + .06, s_painteye), (three.t0 - .10, s_lights), (three.at(11) - .08, s_finally), (three.at(15) - .42, s_theyblink),
         (sniff.t0 - .08, s_nose), (sniff.at(6) - .10, s_tap), (hum.t0 - .08, s_fur), (hum.at(8) - .08, s_hum), (sun.t0 - .10, s_dawn), (sun.at(6) - .16, s_click), (go.t0 - .08, s_go), (go.at(6) - .08, s_world), (eye.t0 - .08, s_eye), (end.t0 - .08, s_lens), (end.at(3) - .10, s_frozen)]
STARTS = [a for a, _ in SHOTS] + [TOTAL]

def uichain(c, t):
    """The sun in the clock has a chain too. It has been there since the first second."""
    p = 12 * math.exp(-((t - CLICK) * 9) ** 2) if t > CLICK - .4 else 0; x = 938 + 1.5 * math.sin(t * 2); n = 7
    for i in range(n): c.new_path(); c.arc(x, 244 + (i * 8.2) + p * i / n, 3.4, 0, 2 * math.pi); fill_stroke(c, GOLD_, 2.6)
    c.new_path(); c.arc(x, 244 + n * 8.2 + 3 + p, 7, 0, 2 * math.pi); fill_stroke(c, EMBER, 4)
def draw(c, t):
    c.set_source_rgb(*rgb('0B0814')); c.paint(); SUNNY[0] = 1.0 if t >= CLICK else 0.0
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore()
    if f not in (s_title, s_frozen): night_clock(c, minute(t), M0, M1, 1.0, math.exp(-((t - CLICK - .15) * 2.6) ** 2) * 1.6 if t > CLICK - .3 else 0); uichain(c, t)
    draw_caption(c, CH, t, CAP_Y, hide=('title',))

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/ep13_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
