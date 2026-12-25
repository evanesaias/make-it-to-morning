"""Episode 19: the door. A fire in the hallway, a door that is hot, two minutes. He does everything right and gets out through the window. At sunrise the crew carries his bedroom door onto the lawn and turns it around: burned black, except for two hands.
Somebody held it shut. To keep the fire out, or to keep him in? The question is an A or B on the two palms, and nobody answers it.
It is in the picture from the first second: the line of light under the door has two gaps in it. One of them moves. Behind the door, in the cut-open hallway, there is a place where nothing burns, and later there is a shape in the window.
The smoke is the clock: it comes down from the top of the picture, swallows the clock of the channel and does not stop at a cut."""
import sys
from assets_fire import *
from assets_moose import from_behind
from assets_cave import soundword
from assets_home import crew

PLAN = [('hook', .06, .24), ('call', .05, .22), ('title', .05, .44), ('low', .05, .66), ('shut', .05, .26), ('two', .05, .20), ('leave', .05, .34), ('out', .05, .55), ('sun', .05, .32), ('side', .05, .34), ('turn', .05, .95), ('held', .05, 1.05), ('end', .05, 2.62)]
L, TOTAL = timeline('ep19', PLAN)
CH = caption_chunks(L)
hook, call, title, low, shut, two, leave, out, sun, side, turn, held, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and ch['t0'] > hook.at(11) - .10: ch['col'] = EMBER
CH = [ch for ch in CH if ch['key'] != 'title']
CH[-1]['t1'] = min(CH[-1]['t1'], end.t1 + .12)      # the countdown stands where the words were
TOUCH = hook.words[10][2] - .06                # hot. The hiss comes when the word is over
STEP = low.t1 + .06                            # when nobody talks, the two gaps under the door move, one after the other
SLAM = shut.words[13][2] - .02
T1, T2 = turn.at(2) - .04, turn.words[4][2] - .02    # the door goes round, until only its edge is left
FEET = held.t1 + .34                           # and once more, what was under it
ASK, BLACK = end.t1 + .16, TOTAL - .54         # three, two, one; then the light goes out, and somebody knocks
M0, M1 = 108, 449      # 1:48 AM; 7:29 AM, sunrise in Columbia, South Carolina, on Jan 1
CLOCK = clock([(0, 108), (low.t0, 108.4), (low.t1, 109), (out.t0, 110), (out.t1, 113), (sun.t0 - .06, 116), (sun.t0 + .26, 449), (TOTAL, 456)])
_S = [(0, -260), (call.at(8), -200), (call.t1, 20), (title.t1, 92), (low.at(5), 128), (low.at(9), 166), (low.at(12), 300), (low.at(13), 352), (shut.t0, 430), (shut.at(11), 448), (shut.at(16), 470), (two.t0, 470), (two.at(6), 520), (leave.t0, 590), (leave.at(6), 640), (out.t0, 740)]
def smoke_y(t):
    for (a, x), (b, y) in zip(_S, _S[1:]):
        if t <= b: return lerp(x, y, ease(ramp(t, a, b)) if y - x > 100 else ramp(t, a, b))
    return _S[-1][1]
def sm(t, sp, ph=0.0): return math.sin(t * sp + ph)
def red(c, t, a=.20): wash(c, (1, .16, .14), a * beep19(t))
def dim(c, a=.35, holes=(), col=(.02, .02, .08)):
    c.push_group(); c.set_source_rgba(*col, a); c.paint(); c.set_operator(cairo.OPERATOR_DEST_OUT)
    for x, y, r in holes: g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, 0, 0, 0, 1); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint()

# ---------------- 1:48 AM ----------------
def s_alarm(c, t, u, d):
    """Awake."""
    j = 30 * math.exp(-u * 7) * math.cos(u * 26)
    with Cam(c, 1.03 + .05 * ease(u / d), 400, 860):
        room19(c, t, .52, dx=-96, alarm=1.0, reach=520); dim(c, .22, [(400, 1000, 620), (860, 372, 300)]); x, y, r = 760, 930 - j, 188; pj19(c, x, y, r, t, hands=((-.66, 1.62), (.66, 1.62)), bends=(1, -1), mood='shock', look=(-1.1, .05), tilt=-.05)
        path(c, ('M', x - 330, 1980), ('C', x - 330, y + 420, x - 250, y + 300, x - 120, y + 296), ('L', x + 150, y + 296), ('C', x + 270, y + 300, x + 360, y + 420, x + 360, 1980), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('4B6FD8', .82), 20); [line(c, [(x - 200 + 95 * i, y + 330), (x - 260 + 118 * i, 1980)], 15, mt('6C8DEB', .82), .7) for i in range(5)]; line(c, [(x - 150, y + 306), (x + 176, y + 306)], 56, INK); line(c, [(x - 150, y + 306), (x + 176, y + 306)], 34, mt('F4EEE2', .86)); [(c.new_path(), c.arc(x + k * .60 * r, y + 1.58 * r, r * .25, 0, 2 * math.pi), fill_stroke(c, EMBER, r * .09)) for k in (-1, 1)]; lgrad(c, 0, 0, 700, 0, ((0, rgb('FF8A3D'), .22 * flick19(t)), (1, rgb('FF8A3D'), 0))); c.paint()
    red(c, t); vignette(c, .44)
def s_handle(c, t, u, d):
    """With the back of the hand."""
    q = t - TOUCH; k = ease(ramp(q, -.62, 0)); b = out_cubic(max(0, q) / .28) if q > 0 else 0; x, y = lerp(lerp(120, 440, k), 170, b), lerp(lerp(1360, 930, k), 1240, b); sh = shake(t, TOUCH, 20, 8, 50)
    with Cam(c, 1.0 + .10 * ease(u / d), 620, 780, 0, sh):
        c.set_source_rgb(*mt('E9E1D2', .46)); c.paint(); rrect_(c, -200, -300, 660, 1130, 24, mt('DACFBD', .46), 20, mt('8A7E86', .5)); rrect_(c, -200, 1010, 660, 1400, 24, mt('DACFBD', .46), 20, mt('8A7E86', .5)); line(c, [(956, -20), (956, 1960)], 60, rgb('FF7A2E'), .35 * flick19(t)); line(c, [(956, -20), (956, 1960)], 18, rgb('FFB04A'), .95 * flick19(t)); c.rectangle(966, -20, 300, 1960); fillc(c, mt('B9C2E8', .5)); line(c, [(972, -20), (972, 1960)], 16, INK)
        knob19(c, 650, 800, 168, .72, .70 + .25 * flick19(t) * k, t); hot19(c, 650, 600, 190, t, .55 + .35 * k); star19(c, 214, 330, 44, .2, 'C8FFB0', .8); star19(c, 330, 1330, 34, .5, 'C8FFB0', .8); backhand19(c, x, y, 190, .55 - .35 * b)
        if q > 0: [puff(c, 520 + 46 * math.sin(i * 2 + t * 9), 900 - 330 * v - 20 * i, 22 + 74 * v, (.95, .95, 1), .7 * (1 - v)) for i in range(7) for v in [clamp(q / .75 - .03 * i)] if v > 0]; soundword(c, 'TSSS!', 430, 610, 190, PAPER, q, 1.4, 0, -60, -.10, .2)
    red(c, t, .12); vignette(c, .42)
def s_donot(c, t, u, d):
    """That door."""
    z = lerp(1.06, 1.34, ease(u / d))
    with Cam(c, z, 540, 960): room19(c, t, .42, dx=-235, bed=False, win=False, things=False, reach=620, hot=.55); dim(c, .48, [(540, 1130, 520), (540, 860, 420)])
    red(c, t, .10); vignette(c, .60)
def s_fire(c, t, u, d):
    """Where it is, and where he is."""
    who = lambda c, x, y: head(c, x, y + 34 + 8 * sm(t, 9), 78, mood='shock', look=(-1, 0), halo=False)
    with Cam(c, lerp(1.0, 1.22, ease(u / d)), 520, 560): ground19(c, 'night'); mailbox19(c, 905, 1262, 230); house19(c, 520, 1130, 900, t, 'night', 1.0, who=who); sparks19(c, t, 280, 420, 480, 120, 14, 5, .9)
    vignette(c, .44)
def s_hall(c, t, u, d):
    """Closer. Nobody has seen anything yet."""
    who = lambda c, x, y: head(c, x, y + 34 + 8 * sm(t, 9), 78, mood='scared', look=(-1.2, .1), halo=False)
    with Cam(c, 1.0, 540, 700):
        c.save(); z = lerp(1.70, 1.84, ease(u / d)); c.translate(540 - 516 * z, 720 - 590 * z); c.scale(z, z); ground19(c, 'night'); house19(c, 520, 1130, 900, t, 'night', 1.0, who=who); c.restore(); sparks19(c, t, 60, 300, 560, 300, 12, 9, .9); glow(c, 180, 760, 620, rgb('FF7A2E'), .16 * flick19(t))
    vignette(c, .46)
def ruler19(c, k, y0=330, y1=1180, x=930):
    """How much of the room is left, in minutes."""
    if k <= .02: return
    line(c, [(x, y0), (x, lerp(y0, y1, k))], 26, INK); line(c, [(x, y0), (x, lerp(y0, y1, k))], 11, PAPER)
    for i, w in enumerate(('2:00', '1:30', '1:00', '0:30', '0:00')):
        v = i / 4; a = out_back(ramp(k, v * .85, v * .85 + .15), 1.8)
        if a > .03: Y = lerp(y0, y1, v); line(c, [(x - 44 * a, Y), (x + 44 * a, Y)], 24, INK); line(c, [(x - 44 * a, Y), (x + 44 * a, Y)], 11, PAPER); text(c, w, x - 66, Y + 24, 66 * a, SUN_L if i else EMBER, stroke=10, align='r')
def s_level(c, t, u, d):
    """The smoke is the clock."""
    k = ease(ramp(t, call.at(11) - .05, call.at(14) + .10))
    with Cam(c, 1.0 + .04 * ease(u / d), 540, 900): room19(c, t, .52, dx=-20, bed=False, win=False, reach=470); hero(c, 610, 1236, 560, pack=False, mood='scared', look=(-.5, -1.1), hands=((-.16, .06), (.16, .06)), crouch=.08 + .04 * sm(t, 5))
    ruler19(c, k); red(c, t, .12); vignette(c, .46)
def s_title(c, t, u, d):
    with Cam(c, 1.10 - .06 * ease(u / d), 540, 1000): room19(c, t, .40, dx=-235, bed=False, win=False, things=False, reach=560); dim(c, .34, [(540, 1160, 560)])
    title_words(c, u, 770); red(c, t, .10); vignette(c, .56)

# ---------------- down ----------------
def s_down(c, t, u, d):
    """Get down. No, further."""
    from assets_ice import prone
    g = low.words[1][2] - START['s_down']; k = ease(ramp(u, g - .22, g + .03)); w = u * 11
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 1000):
        room19(c, t, .52, dx=120, bed=False, reach=430)
        if k < .55: hero(c, 560, 1250, 580, pack=False, mood='shock', look=(-.4, -1), crouch=.9 * k, hands=((-.18, .10), (.18, .10)))
        else: x = 440 + 26 * u; a = .5 * math.sin(w); prone(c, x, 1112 - 6 * abs(math.sin(w)), 108, t, .02 * math.sin(w), .5, ((-1.9 - .35 * a, 1.05), (-1.55 + .35 * a, 1.25)), 0, True, (1, 1), mood='scared', look=(-.8, -.4))
        snowless = u - g - .03; [puff(c, 560 + (i - 4) * 70 * out_cubic(snowless / .5), 1210 - 20 * (i % 3), 16 + 40 * clamp(snowless / .5), rgb('8A7A90'), .5 * (1 - clamp(snowless / .6))) for i in range(9)] if snowless > 0 else None
    red(c, t, .12); vignette(c, .46)
def s_clock(c, t, u, d):
    """Goodbye, clock."""
    k = ease(ramp(u, .02, .24)); wv = .16 * sm(t, 16)
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 1000): room19(c, t, .46, dx=300, bed=False, reach=430); pj19(c, 520, lerp(1130, 1040, k), 172, t, hands=((-1.0, 3.2), (1.42 + wv, lerp(1.6, -.62, k))), bends=(1, -1), mood='sad' if u > .35 else 'calm', look=(0, -1.3), tilt=.04)
    red(c, t, .10); vignette(c, .46)
def s_floor(c, t, u, d):
    """Down here one can breathe. And see."""
    st_ = ease(ramp(t, STEP, STEP + .16)); X0, X1, Y = 40, 830, 830
    with Cam(c, 1.0 + .07 * ease(u / d), 430, 860):
        c.rectangle(-200, -200, W + 400, Y + 200); lgrad(c, 0, 0, 0, Y, ((0, mt(WALL19D, .5), 1), (1, mt(WALL19, .5), 1))); c.fill(); c.rectangle(-200, Y, W + 400, 1400); lgrad(c, 0, Y, 0, H, ((0, mt('7A5464', .62), 1), (.5, mt(FLOOR19, .62), 1), (1, '140E1E', 1))); c.fill(); [line(c, [(540 + (x - 540) * .7, Y), (540 + (x - 540) * 3.4, H + 80)], 9, INK, .40) for x in range(-600, 1800, 170)]
        rrect_(c, X1 + 70, Y - 70, 700, 74, 4, mt('B9C2E8', .5), 14); rrect_(c, X1 + 6, -300, 78, Y + 300, 4, mt('B9C2E8', .56), 14); rrect_(c, X0 - 84, -300, 78, Y + 300, 4, mt('B9C2E8', .56), 14); rrect_(c, X0, -300, X1 - X0, Y + 300 - 34, 4, mt('F4EEE2', .52), 14); rrect_(c, X0 + 110, -300, X1 - X0 - 220, Y + 130, 12, mt('E4DACB', .50), 12, mt('8A7E86', .5)); star19(c, 150, Y - 96, 42, .3); star19(c, 700, Y - 130, 32, -.2)
        underlight19(c, X0 + 6, X1 - 6, Y, t, 44, True, 620, 1.0, fx=(.30 + .050 * ease(ramp(t, STEP + .24, STEP + .38)), .55 + .055 * st_), fw=.135, spread=.75)
        x, y, r = 742, 1000, 178; br = .5 - .5 * math.cos(u * 4.4); [(c.new_path(), c.move_to(x - 560 + 60 * i - 240 * v, y + 60 + 36 * i), c.curve_to(x - 480 + 60 * i, y + 30 + 36 * i, x - 330 + 30 * i, y + 90 + 26 * i, x - 190, y + 70 + 6 * i), c.set_source_rgba(.70, .92, 1, .55 * br), c.set_line_width(11), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for i in range(4) for v in [0]]
        path(c, ('M', x + 60, y + 60), ('C', x + 200, y - 40, x + 420, y - 30, x + 700, y - 20), ('L', x + 700, y + 330), ('L', x + 120, y + 330), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, TEAL, 20); [(c.new_path(), c.arc(x + 230 + 70 * i, y + 80 + 50 * (i % 2), 17, 0, 2 * math.pi), fillc(c, 'FFE08A'), c.new_path(), c.arc(x + 239 + 70 * i, y + 75 + 50 * (i % 2), 14, 0, 2 * math.pi), fillc(c, TEAL)) for i in range(3)]; soft(c, x - 30, y + r * .98, 260, 40, (.05, .03, .10), .6); head(c, x, y + 6 * br, r, mood='shock' if t > STEP + .16 else 'calm' if u > .4 else 'tired', look=(-.35, .5) if t < STEP + .16 else (1.1, -.35), tilt=-1.18, halo=False, talk=.35 * br * (t < low.t1), blink=1 if 1.05 < u < 1.15 else 0); sleeve(c, (x + 210, y + 230), (x - 120, y + 250), 170, 1)
    vignette(c, .46)

# ---------------- the door is always open ----------------
def s_open(c, t, u, d):
    """Monday, Tuesday, Wednesday."""
    n = 3; i = min(n - 1, int(u / (d / n))); v = u - i * d / n; S = .74 + .015 * i; day = ('MONDAY', 'TUESDAY', 'WEDNESDAY')[i]; tone_ = ((.02, .02, .10), (.03, .02, .12), (.02, .04, .10))[i]
    def him(c): x, y = 1010, 830; head(c, x + (0, 30, -24)[i], y + 5 * sm(t, 2.2), 88, blink=1, mood='calm', halo=False, tilt=(-.10, .26, -.30)[i]); [text(c, 'z', x + 130 + 44 * j, y - 120 - 74 * j - 12 * sm(t, 2, j), 76 + 18 * j, rgb('DDE8FF')) for j in range(3) if (v * 5 + 1) > j]
    c.set_source_rgb(*mt('241A34', .50)); c.paint(); c.save(); c.translate(540 - 620 * S, 1130 - 1180 * S); c.scale(S, S); room19(c, t, .58, dx=0, door='open', fire=0, him=him, things=False, win=True); c.restore()
    dim(c, .20, [(300, 860, 460), (820, 880, 420)], tone_); k = out_back(ramp(v, 0, .16), 1.6)
    if k > .03:
        with Cam(c, k, 560, 506): w = tw(day, 74) + 70; rrect_(c, 560 - w / 2, 456, w, 100, 30, INK, 0); text(c, day, 560, 532, 74, PAPER)
    vignette(c, .46)
def s_shut(c, t, u, d):
    """Tonight."""
    q = t - SLAM; k = clamp(1 + q / .10); sh = shake(t, SLAM, 22, 7, 46); z = lerp(1.0, 1.10, ease(u / d))
    with Cam(c, z, 540, 860, 0, sh):
        if q < -.02: room19(c, t, .50, dx=-235, bed=False, win=False, things=False, door='open', fire=0)
        else: room19(c, t, .50, dx=-235, bed=False, win=False, things=False, reach=620, hot=.4); dim(c, .30, [(540, 1130, 560), (540, 800, 460)])
    if q > 0: [line(c, [(540 + math.cos(a) * 330, 850 + math.sin(a) * 420), (540 + math.cos(a) * (420 + 60 * clamp(q / .2)), 850 + math.sin(a) * (520 + 70 * clamp(q / .2)))], 14, PAPER, 1 - clamp(q / .28)) for a in [i * .524 + .26 for i in range(12)] if q < .28]
    red(c, t, .10 * (q > 0)); vignette(c, .52)
def s_cut(c, t, u, d):
    """A thousand degrees, two inches of wood, a hundred degrees."""
    a, b = out_back(ramp(t, shut.at(24) - .02, shut.at(24) + .22), 1.7), out_back(ramp(t, shut.at(28) - .02, shut.at(28) + .22), 1.7)
    back = ease(ramp(t, shut.at(19) - .1, shut.at(22) + .15))
    with Cam(c, lerp(2.15 + .10 * ramp(t, shut.at(16), shut.at(19)), 1.0 + .04 * ease(u / d), back), lerp(600, 540, back), lerp(1010, 900, back)):
        cutopen19(c, t); thermo19(c, 200, 1010, 300, lerp(.12, .96, ease(ramp(t, shut.at(19), shut.at(26)))), '1,000\u00b0', 'FF4A2A', t, a); thermo19(c, 868, 1010, 300, .15 + .02 * sm(t, 3), '100\u00b0', '4B8FE0', t, b); from_x = 700; hero(c, from_x, 1190, 250, pack=False, mood='calm' if t < shut.at(24) else 'shock', look=(-1, 0), hands=((-.16, .18), (.16, .18)), crouch=.55, facing=-1)
    vignette(c, .40)

# ---------------- the other way out ----------------
def s_plan(c, t, u, d):
    """Two."""
    k1, k2 = ease(ramp(t, two.at(3) - .06, two.at(3) + .22)), ease(ramp(t, two.at(4) + .02, two.at(4) + .32)); q = t - two.words[5][2] + .10
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 900, rot=.012): plan19(c, t, k1, k2); cross_(c, 226, 890, 66, q); tick_(c, 926, 900, 56, q - .10)
    vignette(c, .38)
def s_window(c, t, u, d):
    """That one."""
    from assets_ice import prone
    w = u * 13; x = lerp(300, 420, u / d)
    with Cam(c, 1.02 + .06 * ease(u / d), 640, 960): room19(c, t, .56, dx=960, bed=True, things=False, wind=.5 + .5 * sm(t, 3)); glow(c, 570, 760, 420, rgb('9CC8FF'), .35); c.save(); c.translate(x, 1108); c.scale(-1, 1); prone(c, 0, 0 - 6 * abs(math.sin(w)), 100, t, .02 * math.sin(w), .6, ((-1.9 - .35 * math.sin(w), 1.05), (-1.55 + .35 * math.sin(w), 1.25)), 0, True, (1, 1), mood='scared', look=(-.8, -.6)); c.restore()
    red(c, t, .10); vignette(c, .46)
def s_ladder(c, t, u, d):
    """It has made itself at home."""
    g = two.at(15) - START['s_ladder']; pull = ease(ramp(u, g + .10, d + .05)); rch = ease(ramp(u, g - .25, g + .08)); y0 = 830
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 980):
        c.set_source_rgb(*mt('0E0A1C', 1)); c.paint(); c.rectangle(-60, 1150, W + 120, 900); lgrad(c, 0, 1150, 0, H, ((0, mt('6E4C5C', .60), 1), (1, '140E1E', 1))); c.fill(); soft(c, 540, 1080, 560, 330, rgb('FFC98A'), .30); rrect_(c, -80, y0 - 330, W + 160, 210, 40, mt('4B6FD8', .66), 20); [line(c, [(80 + 160 * i, y0 - 320), (70 + 162 * i, y0 - 130)], 16, mt('6C8DEB', .66), .7) for i in range(7)]; rrect_(c, -80, y0 - 130, W + 160, 120, 16, mt('9A5E48', .66), 20); [rrect_(c, x, y0 - 14, 104, 420, 10, mt('7C4938', .66), 18) for x in (-20, 996)]
        x, y = lerp(560, 470, pull), 1080 + 90 * pull; z = 1 + .24 * pull; w = 560 * z; h = 190 * z; rrect_(c, x - w / 2, y - h, w, h, 14, rgb('E8475F'), 17); line(c, [(x - w / 2 + 14, y - h * .74), (x + w / 2 - 14, y - h * .74)], 8, INK, .4); text(c, 'LADDER', x, y - h * .22, 118 * z, PAPER, track=4); [(oval(c, x + k * 62 * z, y - h - 26 * z, 25 * z, 30 * z), fill_stroke(c, (1, 1, 1), 10), c.new_path(), c.arc(x + k * 62 * z + 7, y - h - 22 * z, 10 * z, 0, 2 * math.pi), fillc(c, INK)) for k in (-1, 1)] if False else None
        rrect_(c, 800, 890, 116, 92, 6, rgb('E9B44C'), 13); c.save(); c.rectangle(812, 902, 92, 68); c.clip(); c.set_source_rgb(*rgb('9CC8F0')); c.paint(); ladder19(c, 842, 896, 80, 26, t); ladder19(c, 880, 924, 60, 18, t); c.restore(); rrect_(c, 200, 1160, 250, 56, 12, mt('6E9A62', .8), 11); text(c, 'HOME', 325, 1204, 44, PAPER)      # a doormat, and a picture of the family
        for i in range(5): X = (150, 246, 930, 720, 870)[i]; Y = (1130, 1142, 1130, 1120, 1146)[i]; [line(c, [(X, Y - 10), (X + 17 * math.cos(a), Y - 10 + 14 * math.sin(a))], 5, rgb('8A7E96'), .8) for a in [j * .7 for j in range(9)]]
        if rch > .02: hx, hy = lerp(1240, x + w / 2 - 20, rch), lerp(1560, y - h * .4, rch); sleeve(c, (1220, 1720), (hx, hy), 230, 1)
    red(c, t, .10); vignette(c, .46)
def s_leave(c, t, u, d):
    """Only things."""
    q1, q2 = t - leave.at(2) - .10, t - leave.at(5) - .10; second = t > leave.at(3) - .05
    with Cam(c, 1.0 + .08 * ease(u / d), 540, 980):
        room19(c, t, .40, dx=560, bed=False, win=False, things=False); dim(c, .35, [(540, 1040, 560)])
        if not second:
            rrect_(c, 150, 1120, 780, 60, 14, mt('9A5E48', .8), 16); [rrect_(c, X, 1176, 60, 500, 8, mt('7C4938', .8), 15) for X in (200, 820)]; rrect_(c, 330, 800, 420, 290, 24, rgb('2B2F5C'), 17); rrect_(c, 354, 824, 372, 232, 10, rgb('9CC8F0'), 9); [rrect_(c, 366 + 33 * i, 832, 28, 18, 4, PAPER, 4) for i in range(10)]; text(c, '47 TABS', 540, 972, 72, INK); path(c, ('M', 300, 1090), ('L', 780, 1090), ('L', 850, 1124), ('L', 230, 1124), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('C9D0EE'), 15); cross_(c, 540, 960, 150, q1)
        else:
            for k, X in ((-1, 380), (1, 700)): c.save(); c.translate(X, 1150); c.scale(1.0, 1); path(c, ('M', -130, 0), ('L', -130, -110), ('C', -120, -160, -50, -170, -36, -130), ('C', 10, -90, 90, -84, 134, -50), ('C', 150, -30, 146, 0, 136, 0), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, EMBER, 17); rrect_(c, -140, -18, 290, 44, 18, PAPER, 14); [line(c, [(-20 + 34 * i, -112 + 14 * i), (4 + 34 * i, -84 + 12 * i)], 11, PAPER) for i in range(3)]; c.restore()
            cross_(c, 540, 1070, 150, q2)
    red(c, t, .10); vignette(c, .48)
def s_go(c, t, u, d):
    """One look back, over the sill."""
    S = .65; c.set_source_rgb(*mt('241A34', .42)); c.paint()
    with Cam(c, 1.0 + .10 * ease(u / d), 700, 900):
        c.save(); c.translate(540 - 930 * S, 1130 - 1180 * S); c.scale(S, S); room19(c, t, .46, dx=0, things=False, reach=700, wind=.5 + .5 * sm(t, 3)); glow(c, 1530, 760, 420, rgb('9CC8FF'), .30)
        c.save(); c.rectangle(1330, 380, 400, 556); c.clip(); pj19(c, 1530, 800 + 16 * ease(u / d), 128, t, hands=(None, None), mood='scared', look=(-1.3, .12), tilt=-.05); c.restore(); line(c, [(1300, 946), (1760, 946)], 44, mink(.5)); line(c, [(1304, 946), (1756, 946)], 24, mt('B9C2E8', .60)); [(c.new_path(), c.arc(1530 + k * 128, 926, 33, 0, 2 * math.pi), fill_stroke(c, EMBER, 13)) for k in (-1, 1)]; [line(c, [(1530 + k * 74, 946), (1530 + k * 74, 1010)], 20, INK) for k in (-1, 1)]; [line(c, [(1530 + k * 74, 946), (1530 + k * 74, 1006)], 9, PAPER) for k in (-1, 1)]; c.restore()
    red(c, t, .10); vignette(c, .50)

# ---------------- out ----------------
def s_climb(c, t, u, d):
    """Down."""
    k = ease(clamp(u / d)); x, y = 727, lerp(560, 900, k); w = u * 16
    with Cam(c, 1.75, 700, 760):
        ground19(c, 'night'); house19(c, 520, 1130, 900, t, 'night', 1.0, ladder=1.0); [puff(c, 700 + 26 * math.sin(i * 2 + t * 2) - 20 * v, 640 - 260 * v, 24 + 60 * v, rgb('3A3048'), .55 * (1 - v)) for i in range(7) for v in [(t * .5 + i / 7) % 1]]
        for k_ in (-1, 1): a = 16 * math.sin(w + (k_ > 0) * math.pi); line(c, [(x + k_ * 20, y + 66), (x + k_ * 26, y + 100 + a * .5), (x + k_ * 20, y + 138 + a)], 26, INK); line(c, [(x + k_ * 20, y + 66), (x + k_ * 26, y + 100 + a * .5), (x + k_ * 20, y + 138 + a)], 16, TEAL); rrect_(c, x + k_ * 20 - 15, y + 130 + a, 30, 16, 7, PAPER, 5); line(c, [(x + k_ * 30, y + 14), (x + k_ * 40, y - 20 - a * .4), (x + k_ * 27, y - 54 - a)], 22, INK); line(c, [(x + k_ * 30, y + 14), (x + k_ * 40, y - 20 - a * .4), (x + k_ * 27, y - 54 - a)], 13, TEAL); c.new_path(); c.arc(x + k_ * 27, y - 56 - a, 11, 0, 2 * math.pi); fill_stroke(c, EMBER, 5)
        rrect_(c, x - 38, y - 4, 76, 86, 26, TEAL, 8); head(c, x, y - 34, 42, face=False, halo=False, tilt=.05 * math.sin(w))
    vignette(c, .40)
def s_mail(c, t, u, d):
    """Where everybody meets. Tonight that is one person."""
    k = ease(ramp(u, 0, .22)); tk = .7 * abs(sm(t, 13)) if t > out.at(4) else 0
    with Cam(c, 1.0 + .06 * ease(u / d), 560, 900): ground19(c, 'night'); house19(c, 300, 1010, 520, t, 'night', 1.0, ladder=1); sparks19(c, t, 140, 240, 640, 300, 12, 5, .9); mailbox19(c, 372, 1330, 470); pj19(c, 740, 900, 160, t, hands=((-1.0, 3.2), (.98, .50)), bends=(1, 1), soot=1.0, mood='scared', look=(-1, -.1), talk=tk); X, Y = 740 + 1.06 * 160, 900 + .22 * 160; c.save(); c.translate(X, Y); c.rotate(.10); rrect_(c, -26, -72, 52, 144, 13, rgb('2B2F5C'), 10); c.restore(); c.new_path(); c.arc(740 + 1.10 * 160, 900 + .50 * 160, 40, 0, 2 * math.pi); fill_stroke(c, EMBER, 13)
    for i, ch in enumerate('911'):
        a = out_back(ramp(t, out.at(4) - .06 + .13 * i, out.at(4) + .08 + .13 * i), 1.9)
        if a > .04:
            with Cam(c, a, 610 + 130 * i, 520): rrect_(c, 556 + 130 * i, 460, 108, 120, 26, PAPER, 12); text(c, ch, 610 + 130 * i, 556, 98, INK)
    vignette(c, .42)
def s_never(c, t, u, d):
    """Not for the laptop. Not for whatever that is."""
    z = lerp(1.0, 1.36, ease(u / d))
    with Cam(c, z, 400, 560): ground19(c, 'night'); house19(c, 560, 1100, 860, t, 'night', 1.0, ladder=1, shape=.95); sparks19(c, t, 320, 460, 480, 120, 16, 5, .9)
    from_behind(c, 760, 1180, 150, t, 'him', .92, tilt=-.03, pack=False); glow(c, 540, 700, 800, rgb('FF7A2E'), .10 * flick19(t)); vignette(c, .48)

# ---------------- 7:29 AM ----------------
def blanket19(c, x, y, r, t):
    """A grey one from the fire engine, over his shoulders. Draw the head again afterwards."""
    P = [('M', x - r * 1.58, y + r * 9), ('C', x - r * 1.74, y + r * 3.2, x - r * 1.60, y + r * 1.4, x - r * .60, y + r * .94), ('C', x - r * .30, y + r * 1.30, x + r * .30, y + r * 1.30, x + r * .60, y + r * .94), ('C', x + r * 1.60, y + r * 1.4, x + r * 1.74, y + r * 3.2, x + r * 1.58, y + r * 9), 'Z']; path(c, *P); fill_stroke(c, rgb('8E97C4'), r * .115); c.save(); path(c, *P); c.clip(); [line(c, [(x - r * 2, y + r * (2.0 + 1.3 * i)), (x + r * 2, y + r * (2.0 + 1.3 * i))], r * .20, rgb('E8475F'), .85) for i in range(6)]; c.restore(); path(c, *P); c.set_source_rgb(*INK); c.set_line_width(r * .115); c.stroke(); line(c, [(x + r * .04, y + r * 1.26), (x - r * .10, y + r * 3.2), (x + r * .10, y + r * 9)], r * .075, INK, .7)
def him19(c, x, y, r, t, hand=None, bend=-1, **f):
    f.setdefault('halo', False); pj19(c, x, y, r, t, hands=(None, None), **f); blanket19(c, x, y, r, t); rr(c, x - r * .62, y + r * .86, r * 1.24, r * .42, r * .2); fill_stroke(c, mix(TEAL, INK, .22), r * .10); head(c, x, y, r, **f); [soft(c, x + dx * r, y + dy * r, a * r, a * r * .7, (.10, .08, .12), .45) for dx, dy, a in ((-.52, .46, .30), (.40, -.28, .24))]
    if hand: sleeve(c, (x + math.copysign(.9, hand[0]) * r, y + r * 1.75), (x + hand[0] * r, y + hand[1] * r), r, bend)
def dawn19(c, t, hx=540, hs=760, hy=1060, truck=True, sun=(800, 470, 70, 1), **k):
    ground19(c, 'dawn', t=t, sun=sun); house19(c, hx, hy, hs, t, 'dawn', 0, burnt=1, ladder=1, smoke_=.55, **k); truck19(c, hx + hs * .86, hy + 60, 600, t) if truck else None
def s_sunup(c, t, u, d):
    k = ease(ramp(u, 0, d)); q = ease(ramp(t, sun.at(5) - .05, sun.at(5) + .5))
    with Cam(c, 1.10 - .08 * k, 480, 900): dawn19(c, t, 330, 780, 1070, sun=(820, lerp(820, 520, k), 74, 1)); him19(c, 700, 1130, 128, t, mood='calm', look=(-1, -.7), blink=1 if .9 < u < 1.0 else 0)
    vignette(c, .26)
def s_out(c, t, u, d):
    """That was the hallway. Nobody in the window."""
    z = lerp(2.3, 2.12, ease(u / d)); c.save(); c.translate(500 - 215 * z, 700 - 560 * z); c.scale(z, z); dawn19(c, t, 330, 780, 1070, sun=(820, 520, 74, 1)); c.restore(); [puff(c, 420 + 60 * math.sin(i * 2.1 + t) + 60 * v, 520 - 430 * v, 30 + 90 * v, rgb('7A6E86'), .42 * (1 - v)) for i in range(5) for v in [(t * .32 + i / 5) % 1]]; vignette(c, .28)
def carry_door(c, x, y, L_, rot=0.0):
    """The door on its side, his side towards us. x, y: its middle; L_: its length."""
    c.save(); c.translate(x, y); c.rotate(-math.pi / 2 + rot); w = L_ * .47; c.translate(-w / 2, -L_ / 2); doorface19(c, w, L_, 1.0, stars=0); c.restore()
def s_carry(c, t, u, d):
    """Mind the step."""
    lw = shut and sun.at(15) - START['s_carry']; k = clamp(u / d); w = u * 11; x = lerp(200, 560, ease(ramp(u, 0, d * .92))); b = 9 * abs(math.sin(w)); ph = lambda q: ((.13 * math.sin(w + q), -.05 * max(0, math.cos(w + q))), (-.13 * math.sin(w + q), -.05 * max(0, -math.cos(w + q))))
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 960): dawn19(c, t, 330, 700, 1000, truck=False); crew(c, x - 330, 1232, 520, feet=ph(0), hands=((.16, .10), (.24, .12)), facing=1, look=(1, 0), mood='strain'); crew(c, x + 340, 1232, 520, feet=ph(1.5), hands=((-.24, .12), (-.14, .10)), facing=1, look=(1, .1)); carry_door(c, x, 1010 - b, 640, .02 * math.sin(w)); [(c.new_path(), c.arc(x + k_ * 292, 1012 - b + 60, 26, 0, 2 * math.pi), fill_stroke(c, rgb('C98A3C'), 10)) for k_ in (-1, 1)]; him19(c, 940, 1150, 118, t, mood='calm', look=(-1, -.1))
    vignette(c, .26)
def lawn_door(c, t, v, x=540, y=1262, w=430, h=880, hands=1.0, back=True):
    """On the lawn, with the burned house behind it."""
    dawn19(c, t, 250, 560, 960, truck=False, sun=(880, 430, 66, 1)) if back else None; standdoor19(c, x, y, w, h, v, t, 1.0, hands)
def s_side(c, t, u, d):
    """As good as new."""
    p = ease(ramp(u, .15, .45)); pat = .10 * abs(sm(t, 9)) * (u > .45); sh = ramp(t, side.at(4) - .1, side.at(4) + .55)
    with Cam(c, 1.0 + .06 * ease(u / d), 560, 860):
        lawn_door(c, t, 0, 640); him19(c, 238, 850, 138, t, hand=(lerp(1.3, 2.36, p), lerp(2.6, 1.02 + pat, p)), bend=1, mood='happy', look=(1, 0))
        if 0 < sh < 1: c.save(); rr(c, 640 - 215, 1262 - 880, 430, 880, 6); c.clip(); X = lerp(300, 1000, sh); poly(c, [(X, 380), (X + 90, 380), (X - 60, 1262), (X - 150, 1262)]); fillc(c, (1, 1, 1), .55); c.restore(); [star19(c, X_, Y_, 34 * math.sin(math.pi * clamp(sh * 1.6 - z)), 0, 'FFFFFF') for X_, Y_, z in ((470, 440, .1), (830, 560, .35), (500, 1100, .5)) if 0 < sh * 1.6 - z < 1]
    vignette(c, .26)
def s_turn(c, t, u, d):
    """There is another side."""
    v = .5 * ease(ramp(t, T1, T2)); ed = 215 * abs(math.cos(v * math.pi)) + 16 * math.sin(v * math.pi)
    with Cam(c, 1.0 + .10 * ease(u / d), 540, 860):
        lawn_door(c, t, v, 540); [crew(c, 540 + k * (ed + 176), 1290, 600, hands=((-k * .12, .02), (-k * .24, .06)) if k > 0 else ((.12, .02), (.24, .06)), lean=-.10 * k * math.sin(math.pi * v), facing=-k, look=(-k, 0), mood='strain' if 0 < v < .5 else 'calm') for k in (-1, 1)]
    dk = ease(ramp(t, T1, T2 + .1)); wash(c, (.06, .02, .10), .16 * dk); vignette(c, .26 + .20 * dk)
def s_sees(c, t, u, d):
    """He sees it before we do."""
    k = ease(ramp(u, .06, .30))
    with Cam(c, 1.0 + .10 * ease(u / d), 470, 860):
        dawn19(c, t, 150, 620, 1000, truck=False, sun=(560, 420, 66, 1)); him19(c, 430, 930, 235, t, mood='shock' if u > .16 else 'calm', look=(1.3, -.25 - .2 * k), tilt=.03 * k); c.rectangle(905, -60, 300, 2100); fillc(c, '17121C'); c.rectangle(860, -60, 46, 2100); fillc(c, 'D9CDBB'); [line(c, [(x, -40), (x, 2000)], 16, INK) for x in (860, 906)]; lgrad(c, 200, 0, 900, 0, ((0, rgb('0E0818'), 0), (1, rgb('0E0818'), .62 * k))); c.rectangle(-100, -60, 958, 2100); c.fill()
    vignette(c, .30 + .22 * k)
def burnt_view(c, t, y, ember=.5):
    """Close to the other side of the door, which stands on the grass. y: where its top is."""
    lgrad(c, 0, y + 2540, 0, y + 3340, ((0, '2E5A48', 1), (1, '1E3A3E', 1))); c.paint(); [line(c, [(31 + 97 * i, y + 2600 + 60 * (i % 4)), (40 + 97 * i, y + 2630 + 60 * (i % 4)), (49 + 97 * i, y + 2600 + 60 * (i % 4))], 6, rgb('8FC79A'), .5) for i in range(12)]; soft(c, 540, y + 2546, 760, 60, (.02, .03, .05), .8); c.save(); c.translate(-60, y); burntface19(c, 1200, 2540, t, 1, ember, knob=-1); c.restore()
def s_black(c, t, u, d):
    """From the bottom up."""
    burnt_view(c, t, lerp(-1330, -1075, ease(ramp(u, 0, d))), .9); vignette(c, .60)
def s_prints(c, t, u, d):
    """Two."""
    q = turn.at(13) - START['s_prints']; k = ease(ramp(u, .04, q + .16))
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 760): burnt_view(c, t, lerp(-1075, -110, k), .9 - .4 * k)
    vignette(c, .60)
def s_held(c, t, u, d):
    """He puts his own hand next to it."""
    k = ease(ramp(u, .10, .55)); x = 250
    with Cam(c, 1.0 + .07 * ease(u / d), 560, 800): ground19(c, 'dawn', t=t); c.save(); c.translate(410, 100); burntface19(c, 760, 1420, t, 1, .4, knob=-1); c.restore(); him19(c, 210, 800, 150, t, mood='shock' if u > .62 else 'sad', look=(1.1, -.6)); sleeve(c, (210 + .9 * 150, 800 + 1.75 * 150), (lerp(430, 588, k), lerp(1010, 628, k)), 150, -1)
    wash(c, (.06, .02, .10), .20); vignette(c, .46)
def s_feet(c, t, u, d):
    """It was there from the first second."""
    X0, X1, Y = 60, 1020, 900
    with Cam(c, 1.0 + .16 * ease(u / d), 540, 900):
        c.rectangle(-200, -200, W + 400, Y + 200); fillc(c, mt('F4EEE2', .34)); rrect_(c, 170, -300, 740, Y + 150, 14, mt('E4DACB', .32), 14, mt('8A7E86', .4)); c.rectangle(-200, Y, W + 400, 1400); lgrad(c, 0, Y, 0, H, ((0, mt('7A5464', .55), 1), (.5, mt(FLOOR19, .5), 1), (1, '0E0A16', 1))); c.fill(); underlight19(c, X0, X1, Y, t, 56, True, 760, 1.0, fx=(.31, .66), fw=.14, spread=.7)
    vignette(c, .66)
def s_ab(c, t, u, d):
    """A or B. The answer is not in the picture."""
    a, b = out_back(ramp(t, end.at(0) + .02, end.at(0) + .26), 1.9), out_back(ramp(t, end.at(6) - .06, end.at(6) + .18), 1.9); n = ramp(t, ASK, BLACK + .1); z = 1.0 + .03 * ease(ramp(u, 0, end.t1 - end.t0)) + .07 * n ** 1.6
    with Cam(c, z, 540, 760):
        burnt_view(c, t, -110, .5 + .4 * n)
        for k, on, let, col, lab in ((-1, a, 'A', EMBER, ('KEEP THE', 'FIRE OUT')), (1, b, 'B', TEAL, ('KEEP', 'YOU IN'))):
            if on > .04:
                X = 540 + k * 270; glow(c, X, 740, 330, col, .30 * min(1, on)); q = 1 + .10 * math.sin(t * 6) * (n <= 0)
                with Cam(c, on, X, 790): c.new_path(); c.arc(X, 790, 82, 0, 2 * math.pi); fill_stroke(c, col, 17); text(c, let, X, 830, 112, PAPER)
                x = 540 + k * 232
                with Cam(c, on, x, 1080): rrect_(c, x - 196, 1004, 392, 160, 28, PAPER, 14); [text(c, w, x, 1072 + 68 * i, 66, INK) for i, w in enumerate(lab)]
    if t >= ASK:
        v = clamp((t - ASK) / (BLACK - ASK)); m = max(1, 3 - int(v * 3)); fr = (v * 3) % 1
        with Cam(c, 1 + .18 * (1 - ease(fr * 2.5)), 540, 1330): c.new_path(); c.arc(540, 1330, 88, 0, 2 * math.pi); fill_stroke(c, INK, 7, PAPER); c.set_line_width(16); c.set_source_rgb(*SUN); c.new_path(); c.arc(540, 1330, 73, -math.pi / 2, -math.pi / 2 + 2 * math.pi * max(.001, 1 - v)); c.stroke(); text(c, str(m), 540, 1366, 104, PAPER)
    vignette(c, .56); wash(c, (.01, .005, .02), ease(ramp(t, BLACK, BLACK + .14)))

SHOTS = [(0, s_alarm), (hook.at(5) - .06, s_handle), (hook.at(11) - .08, s_donot), (call.t0 - .05, s_fire), (call.at(2) - .06, s_hall), (call.at(8) - .06, s_level), (title.t0 - .06, s_title),
         (low.t0 - .05, s_down), (low.at(9) - .08, s_clock), (low.at(13) - .08, s_floor), (shut.t0 - .05, s_open), (shut.at(11) - .06, s_shut), (shut.at(16) - .08, s_cut), (two.t0 - .05, s_plan), (two.at(6) - .06, s_window), (two.at(10) - .06, s_ladder), (leave.t0 - .05, s_leave), (leave.at(6) - .06, s_go),
         (out.t0 - .05, s_climb), (out.at(2) - .06, s_mail), (out.at(8) - .08, s_never), (sun.t0 - .06, s_sunup), (sun.at(5) - .06, s_out), (sun.at(9) - .06, s_carry), (side.t0 - .06, s_side), (turn.t0 - .06, s_turn), (T2 + .06, s_sees), (turn.at(5) - .10, s_black), (turn.at(11) - .20, s_prints), (held.t0 - .06, s_held), (FEET, s_feet), (end.t0 - .06, s_ab)]
START = {f.__name__: a for a, f in SHOTS}
STARTS = [a for a, _ in SHOTS] + [TOTAL]
INSIDE = {'s_alarm', 's_handle', 's_donot', 's_level', 's_title', 's_down', 's_clock', 's_floor', 's_shut', 's_window', 's_ladder', 's_leave', 's_go', 's_open', 's_cut', 's_plan'}      # the smoke lies over these, whatever they show
DAY = {'s_sunup', 's_out', 's_carry', 's_side', 's_turn', 's_sees', 's_held'}
def sooty(c, t):
    """The clock comes out of the smoke with a cough."""
    q = t - out.t0
    if 0 <= q < 1.4: [puff(c, 200 + 330 * i / 2 + 60 * v, 214 - 120 * v, 26 + 60 * v, rgb('5A4C60'), .7 * (1 - v)) for i in range(4) for v in [clamp(q / .9 - .08 * i)] if 0 < v < 1]
    a = 1 - ramp(t, sun.t0 - .1, sun.t0 + .2)
    if a > .02: [soft(c, x, y, r, r * .6, (.06, .04, .08), .55 * a) for x, y, r in ((160, 236, 60), (330, 190, 46), (640, 232, 70), (850, 196, 50))]

def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; SUNNY[0] = 1.0 if nm in DAY else 0.0
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore()
    if nm in INSIDE:
        if nm != 's_title' and smoke_y(t) < 330: night_clock(c, CLOCK(t), M0, M1)
        y = 322 + 10 * math.sin(t) if nm in ('s_open', 's_cut', 's_plan') else smoke_y(t) + (120 if nm == 's_go' else 0); smoke19(c, t, y, .9 if nm not in ('s_open', 's_plan') else 0, {'s_alarm': 380, 's_cut': 220}.get(nm, 400)); (wash(c, (1, .16, .14), .05 * beep19(t)) if y > 0 and nm not in ('s_open', 's_cut', 's_plan') else None)
    elif nm not in ('s_feet',): night_clock(c, CLOCK(t), M0, M1, 1 - ramp(t, ASK, ASK + .3)); sooty(c, t)
    draw_caption(c, CH, t, CAP_Y)

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/ep19_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
