"""Episode 12: laps. A shark goes round a kayak from dusk to dawn, faster and faster, and he counts. Nothing swims at 143 miles an hour, so it is the kayak that turns: he sits in the middle of a whirlpool.
What gives it away: the fin always passes together with the lighthouse, the horizon climbs a little higher in every shot, the water grunts like a pig, and the kayak is called ROUND TRIP. All angles are real: 6 degrees a second at dusk, 12 at midnight, 36 at four, 120 at six."""
import sys
from assets_kayak import *
from assets_kayak import _dep
from assets_camp import bubble

PLAN = [('hook', 0, .32), ('call', .08, .36), ('lap', .10, .38), ('title', .08, .40), ('q1', .10, 1.72), ('a1', .02, .30), ('fish', .10, .42), ('mid', .14, .38), ('dizzy', .12, .42), ('pig', .14, 1.05), ('four', .12, .38), ('six', .12, .32), ('good', .10, .66), ('sun', .14, .34), ('end', .12, 2.75)]
L, TOTAL = timeline('ep12', PLAN)
CH = caption_chunks(L)
hook, call, lap, title, q1, a1, fish_, mid, dizzy, pig_, four, six, good, sun, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and ch['t0'] > hook.at(6) - .10: ch['col'] = EMBER
M0, M1 = 1092, 1823      # 6:12 PM to sunrise at 6:23: Eastport, Maine, at the end of September
minute = clock([(0, 1092), (title.t0, 1094), (q1.t0, 1096), (a1.t0, 1098), (fish_.t1, 1101), (mid.t0 - .36, 1104), (mid.t0 + .02, 1440), (mid.t1, 1443), (dizzy.t1, 1450), (pig_.t0 - .30, 1452), (pig_.t0 + .10, 1560), (pig_.t1 + .95, 1563), (four.t0 - .30, 1564), (four.t0 + .10, 1680), (four.t1, 1682), (six.t0 - .30, 1684), (six.t0 + .10, 1800), (good.t1 + .3, 1804), (sun.t0 - .34, 1806), (sun.t0 + .04, 1823), (TOTAL, 1824)])
def seconds(m):
    """How long one lap takes at that minute of the night: 60 seconds at 6:12 PM, 30 at midnight, 10 at four, 3 from six on."""
    x = m - 1092; return 60 * .5 ** (x / 348) if x < 348 else 30 * (1 / 3) ** ((x - 348) / 240) if x < 588 else 10 * .3 ** ((x - 588) / 120) if x < 708 else 3.0
LAPS = [0.0]
for m_ in range(1092, 1830): LAPS.append(LAPS[-1] + 60 / seconds(m_ + .5))
def laps(m): return max(1, int(LAPS[max(0, min(len(LAPS) - 1, int(m - 1092)))]))
def dim(c, a, col=(.01, .05, .10)): wash(c, col, a)
def redflash(c, u):
    if 0 < u < .16: wash(c, (1, .2, .2), .26 * (1 - u / .16))
def out_there(c, V, t, isle_=190, fin_=112, sink=0.0, lit=None, sunh=None, glint=None, foam=0.0, crest=1.0, clouds=1.0, dfin=60, beam=1.0, blur=False, near=.12):
    """Sky, land, sea and the shark. The fin is always 14 degrees to the right of the lighthouse."""
    P = V.P; lit = lit or P['lit']; sky_(c, V, t, clouds, sunh); far_isles(c, V); x = V.x(LIGHT)
    if -900 < x < W + 900: isle(c, x, V.y(x) + 5, isle_, t, P, sink, beam)
    sea_(c, V, t, near, crest, glint, foam); x = V.x(SHARK)
    if -500 < x < W + 600:
        if blur: [fin(c, x - V.k * V.rate / 30 * j * .30, V.y(x) + dfin, fin_, t, lit, a=.20, wake=0) for j in (3, 2, 1)]
        fin(c, x, V.y(x) + dfin, fin_, t, lit)
def bust_in(c, t, V, r=122, y=800, hands=((-1.5, 2.6), (1.5, 2.6)), marks=0, over=None, x=540, tilt_=0.0, **face):
    """Him in the front view of the kayak."""
    face.setdefault('lit', V.P['lit'])
    def him(c): c.save(); c.rectangle(-700, -700, W + 1400, 1240 + 700); c.clip(); bustv(c, x, y, r, t, hands=hands, tilt=tilt_, **face); c.restore()
    kayak_front(c, t, him, V.P['lit'], marks, over=over)

# ---------------- six twelve ----------------
def s_fin(c, t, u, d):
    """The first frame is already the fin."""
    k = u / d; V = View(285, 64, 800, 0, day('dusk'), 0)
    with Cam(c, 1.05 - .04 * k, 560, 900, 3 * noise(t * 3), 4 * math.sin(t * 2.2)):
        sky_(c, V, t, 1, (SUNSET, 26, 86)); isle(c, V.x(LIGHT) + 40, 806, 200, t, V.P); sea_(c, V, t, 1.0, 1, SUNSET); kayak_side(c, lerp(610, 650, k), 958, 560, t, him=lambda c: rider(c, t, hands=((-1.7, 1.2), (1.7, 1.2)), mood='shock', look=(-1.2, .7), lit=.97)); fin(c, lerp(262, 490, k), 1190, 430, t, .92)
    vignette(c, .42)
def s_ring(c, t, u, d):
    """Round and round."""
    k = ease(ramp(u, 0, .55)); a = -2.2 + 2 * math.pi * .80 * k + .35 * u
    with Cam(c, 1.08 - .06 * u / d, 540, 860):
        topwater(c, t, .10 * u, day('dusk'), 1.0, 540, 860, .10); dashring(c, 540, 860, 345, 1, PAPER, 10, .85, t * 30); c.new_path(); c.arc(540, 860, 345, -2.2, a); c.set_source_rgba(*EMBER, .9); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); kayak_top(c, 540, 860, 360, -1.15, 1, t, 0, stroke_=0); shark_top(c, 540 + 345 * math.cos(a), 860 + 345 * math.sin(a), 250, a + math.pi / 2, t, speed=12, wake=.6)
    vignette(c, .45)
def marker(c, x, y, s, rot=0.0, lit=1.0):
    """A fat black pen in his mitten, tip at x, y."""
    q = lambda v: nt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .045; poly(c, [(-.05, -.16), (0, 0), (.05, -.16)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, INK, lw); rr(c, -.085, -.40, .17, .26, .03); fill_stroke(c, q('E9EDF8'), lw); rr(c, -.13, -1.35, .26, .98, .07); fill_stroke(c, q('2A3044'), lw); rr(c, -.13, -.95, .26, .20, .01); fillc(c, q(SUN)); c.restore()
def deck_macro(c, t, V, marks, tip=None, big=None, lit=.95, edge=690):
    """The deck right under his nose. big: how far the first stroke is drawn."""
    ink = INK; q = lambda v: nt(v, lit); P_ = [(-80, edge + 40), (240, edge - 14), (560, edge - 30), (860, edge - 10), (1160, edge + 50), (1160, 2000), (-80, 2000)]; c.new_path(); c.move_to(*P_[0]); c.curve_to(200, edge - 24, 820, edge - 34, 1160, edge + 50); c.line_to(1160, 2000); c.line_to(-80, 2000); c.close_path(); lgrad(c, 0, edge, 0, 1700, ((0, mix(q(PINK), (1, 1, 1), .16)), (1, mix(q(PINK), ink, .18)))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(22); c.stroke()
    c.new_path(); c.move_to(-60, edge + 96); c.curve_to(240, edge + 32, 800, edge + 24, 1150, edge + 104); c.set_source_rgba(1, 1, 1, .34); c.set_line_width(20); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if big is not None and big > 0: line(c, [(470, 850), (lerp(470, 456, big), lerp(850, 1130, big))], 34, ink)
    if marks: tallies(c, marks, 96, edge + 130, 6, 120, 3, ink, 17, 9, 1.32, 1.5)
def s_first(c, t, u, d):
    """One."""
    a = hook.at(9) - .10; k = ease(ramp(t, a, a + .20)); dn = ease(ramp(u, .05, a - (t - u))); lift = ease(ramp(t, a + .28, a + .60)); V = View(turning(318, 60, u), 42, 560, 0, day('dusk'), 6)
    x, y = lerp(lerp(700, 470, dn), 456, k), lerp(lerp(640, 850, dn), 1130, k); x += 190 * lift; y -= 210 * lift
    with Cam(c, 1.0 + .05 * ease(u / d), 500, 900):
        out_there(c, V, t, 170, 150, sunh=(SUNSET, 26, 74), glint=SUNSET, dfin=66); deck_macro(c, t, V, 0, big=k); hx, hy = x + 92, y - 170; sleeve(c, (1220, 1560), (hx + 60, hy + 40), 230, 1, nt(TEAL, .95), nt(EMBER, .95)); marker(c, x, y, 290, .38, .95); c.save(); c.translate(hx, hy); c.rotate(-.5); oval(c, 0, 0, 74, 56); c.restore(); fill_stroke(c, nt(EMBER, .95), 17)
    vignette(c, .42)
def s_dusk(c, t, u, d):
    """Small boat, big sea. Look how all of it slides to the right."""
    V = View(turning(290, 60, u), 60, 880, 0, day('dusk'), 6); s_ = ease(u / d)
    with Cam(c, 1.10 - .10 * s_, 500, 960):
        out_there(c, V, t, 190, 100, sunh=(SUNSET, lerp(44, 6, s_), 78), glint=SUNSET, dfin=52); kayak_side(c, 440, 1060, 520, t, him=lambda c: rider(c, t, hands=((-1.5, 1.5), (1.3, -.10)), front=(True, True), mood='calm' if u < 1.3 else 'scared', look=(-1.0, -.1) if u < 1.6 else (1.2, 0), lit=.95))
    vignette(c, .42)
def s_dinner(c, t, u, d):
    """From down here a kayak looks like something else."""
    a, b = call.at(8) + .22, call.at(11) - .04; k = out_back((t - a) / .28, 1.5); bi = out_back((t - b) / .26, 1.7); P = day('dusk')
    with Cam(c, punch(u, .04) + .05 * u / d, 520, 860):
        below(c, t, 510, P); kayak_side(c, 700, 510, 500, t, him=lambda c: rider(c, t, mood='scared', look=(-.8, 1), lit=.95), sub=.55); shark(c, 480, 1030 + 9 * math.sin(t * 2), 860, t, look=(.1, -1.1), mouth=.35 + .25 * math.sin(t * 9) * (t > b), bib=bi > .4, fork=bi > .4, brow=.6)
        think(c, 300, 712, 250, 118, (760, 950), k); (hotdog(c, 300, 734, 350 * max(.02, k), .04 * math.sin(t * 6)) if k > .1 else None)
        if bi > .1: [line(c, [(840 + 60 * math.cos(q), 980 + 60 * math.sin(q)), (840 + 96 * math.cos(q), 980 + 96 * math.sin(q))], 9, SUN, clamp(1 - (t - b) / .5)) for q in (-2.6, -2.0, -1.4, -.8)]
    vignette(c, .45)

# ---------------- one lap ----------------
def s_lap(c, t, u, d):
    """The sea as a clock face."""
    k = ramp(t, lap.t0, lap.at(5) + .34); a = -math.pi / 2 + 2 * math.pi * ease(k); cx, cy, r = 540, 940, 280
    with Cam(c, 1.0 + .04 * u / d, cx, cy):
        topwater(c, t, .6 + .10 * u, day('dusk'), 1.0, cx, cy, .10)
        for i in range(60): an = i * math.pi / 30; r0 = r + (28 if i % 5 else 14); line(c, [(cx + r0 * math.cos(an), cy + r0 * math.sin(an)), (cx + (r + 46) * math.cos(an), cy + (r + 46) * math.sin(an))], 6 if i % 5 else 12, PAPER, .8 if (an + math.pi / 2) % (2 * math.pi) > (a + math.pi / 2) else .95)
        c.new_path(); c.move_to(cx, cy); c.arc(cx, cy, r, -math.pi / 2, a); c.close_path(); fillc(c, SUN, .22); c.new_path(); c.arc(cx, cy, r, -math.pi / 2, a); c.set_source_rgb(*SUN); c.set_line_width(18); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); kayak_top(c, cx, cy, 300, -math.pi / 2, 1, t); shark_top(c, cx + r * math.cos(a), cy + r * math.sin(a), 225, a + math.pi / 2, t, speed=12, wake=.5)
    lapboard(c, 1, 60, out_back((t - lap.at(4) + .04) / .28, 1.6), 540, 442, .92); vignette(c, .45)
def s_hundred(c, t, u, d):
    """A tape measure for the brave."""
    V = View(turning(296, 60, u), 75, 860, 0, day('dusk'), 6); a = lap.at(9) - .05; k = ease(ramp(t, lap.at(7) - .1, a)); xf = V.x(SHARK); yy = 690
    with Cam(c, punch(u, .04), 540, 900):
        out_there(c, V, t, 170, 130, sunh=(SUNSET, 4, 74), glint=SUNSET, dfin=74); kayak_side(c, 270, 1100, 640, t, him=lambda c: rider(c, t, hands=((-1.4, 1.5), (1.9, -.15)), mood='scared', look=(1.3, -.1), lit=.95)); x0, x1 = 360, lerp(360, xf + 20, k)
        for w_, col in ((22, INK), (10, SUN)): line(c, [(x0, yy), (x1, yy)], w_, col); line(c, [(x0, yy - 34), (x0, yy + 34)], w_, col); line(c, [(x1, yy - 34), (x1, yy + 34)], w_, col) if k > .95 else None
        [line(c, [(x0 + 48 * i, yy - (18 if i % 5 else 30)), (x0 + 48 * i, yy)], 6, INK) for i in range(int((x1 - x0) / 48) + 1)]
    z = out_back((t - a) / .26, 1.8); (text(c, '100 FEET', 640, 620, 128 * max(.05, z), PAPER, stroke=18) if z > .05 else None); vignette(c, .42)
def s_never(c, t, u, d):
    """It passes behind him, and so does the lighthouse."""
    V = View(turning(330.5, 60, u), 36, 850, 0, day('dusk', 'night', .16), 6); xf = V.x(SHARK); lk = clamp((xf - 660) / 420, -1.4, 1.4)
    c.save(); c.translate(100, 0)
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 860):
        c.save(); c.translate(-100, 0); c.scale(1.0, 1.0); out_there(c, V, t, 250, 150, dfin=86); c.restore(); bust_in(c, t, V, 128, 800, marks=5, mood='scared', look=(lk, -.05), blink=1 if 1.40 < u < 1.50 else 0)
    c.restore(); vignette(c, .45)
def s_title(c, t, u, d):
    """The first stars."""
    V = View(turning(311, 60, u), 58, 1010, 0, day('dusk', 'night', .62), 6)
    with Cam(c, 1.05 - .05 * ease(u / d), 540, 1000):
        out_there(c, V, t, 200, 92, dfin=52); back_in(c, 560, 1120, 82, t, V.P['lit'], ((-1.8, 2.3), (1.8, 2.3)), .05 * math.sin(t * 2), 5, .06 * math.sin(t * 1.5)); lgrad(c, 0, 300, 0, 930, ((0, '04141F', 0), (.3, '04141F', .42), (.75, '04141F', .42), (1, '04141F', 0))); c.rectangle(-60, 300, W + 120, 630); c.fill()
    with Cam(c, .97, CX, 620): title_words(c, u, 620)
    vignette(c, .5)

# ---------------- paddle ----------------
def s_island(c, t, u, d):
    """The spyglass keeps having to catch up with it."""
    j = sum(ease(ramp(u, q, q + .16)) for q in (.62, 1.32)); V = View(turning(303.2, 60, u) + 4.0 * j, 24, 990, 0, day('dusk', 'night', .35), 6); k = out_back(ramp(u, 0, .24), 1.2)
    with Cam(c, lerp(.6, 1.0, min(1, k)) + .02 * math.sin(t * 9) * (1 - ramp(u, .3, .6)), 540, 820):
        out_there(c, V, t, 380, 220, dfin=100); c.save(); c.rectangle(-700, -700, W + 1400, H + 1400); c.new_sub_path(); c.arc_negative(540, 820, 450, 2 * math.pi, 0); fillc(c, '05070F'); c.restore(); c.new_path(); c.arc(540, 820, 456, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(64); c.stroke_preserve(); c.set_source_rgb(*rgb('C9963E')); c.set_line_width(36); c.stroke(); c.new_path(); c.arc(540, 820, 420, -2.5, -1.7); c.set_source_rgba(1, 1, 1, .35); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def snail(c, x, y, s):
    """Slow. Its shell is a hint."""
    c.save(); c.translate(x, y); c.scale(s, s); lw = .08; c.set_line_join(cairo.LINE_JOIN_ROUND); c.new_path(); c.move_to(-1.0, .55); c.curve_to(-.5, .62, .5, .62, .72, .55); c.curve_to(1.10, .46, 1.12, -.20, .98, -.34); c.curve_to(.78, -.44, .62, -.20, .62, .05); c.curve_to(.4, .28, -.4, .30, -1.0, .55); c.close_path(); fill_stroke(c, rgb('F0C08A'), lw); [(line(c, [(.86 + .10 * k, -.30), (.88 + .20 * k, -.66)], .11, INK), line(c, [(.86 + .10 * k, -.30), (.88 + .20 * k, -.66)], .05, rgb('F0C08A')), c.new_path(), c.arc(.88 + .20 * k, -.70, .075, 0, 2 * math.pi), fillc(c, INK)) for k in (-1, 1)]; c.new_path(); c.arc(-.14, -.12, .60, 0, 2 * math.pi); fill_stroke(c, TEAL, lw); line(c, [(-.14 + (.50 * i / 46) * math.cos(i * .34), -.12 + (.50 * i / 46) * math.sin(i * .34)) for i in range(47)], .085, INK); c.restore()
def splat(c, x, y, s, t=0):
    """Water going everywhere."""
    c.save(); c.translate(x, y); c.scale(s, s); lw = .075; c.set_line_join(cairo.LINE_JOIN_ROUND); P = [(-1.0, .55), (-1.02, .05), (-.66, .24), (-.66, -.52), (-.28, -.02), (0, -.86), (.28, -.02), (.66, -.52), (.66, .24), (1.02, .05), (1.0, .55)]; c.new_path(); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); fill_stroke(c, rgb('8FE0EE'), lw); [(c.new_path(), c.arc(px, py - .06 * math.sin(t * 9 + px * 5), .10, 0, 2 * math.pi), fill_stroke(c, rgb('8FE0EE'), lw * .8)) for px, py in ((-.86, -.42), (-.36, -.66), (.38, -.70), (.88, -.44))]; c.restore()
def blade(c, k, x, y, letter, lab, icon, col, pop_=1.0, good=0.0, bad=0.0):
    """A paddle blade as a quiz card. k: -1 left, 1 right."""
    if pop_ <= .02: return
    with Cam(c, max(.02, pop_) * .93, x, y):
        c.save(); c.translate(x, y); c.scale(k, 1)
        def sh(): c.new_path(); c.move_to(-178, -56); c.curve_to(-150, -190, -40, -214, 80, -204); c.curve_to(176, -192, 190, -120, 190, 0); c.curve_to(190, 130, 160, 206, 60, 212); c.curve_to(-60, 214, -150, 170, -178, 56); c.close_path()
        c.save(); c.translate(0, 12); sh(); fillc(c, (0, 0, 0), .32); c.restore(); sh(); fill_stroke(c, SUN if bad < .01 else mix(SUN, rgb('55608F'), .55 * min(1, bad * 5)), 17); c.restore(); icon(c, x + 6, y - 40); text(c, lab, x + 6, y + 150, 76, INK); c.new_path(); c.arc(x + k * 104, y - 184, 50, 0, 2 * math.pi); fill_stroke(c, col, 13); text(c, letter, x + k * 104, y - 162, 62, PAPER)
    if bad > 0: cross_(c, x, y - 30, 118, bad)
    if good > 0: tick_(c, x - k * 120, y - 180, 62, good)
def s_paddle(c, t, u, d):
    """A on one blade, B on the other. The wrong one goes under."""
    V = View(turning(322, 60, u), 60, 860, 0, day('dusk', 'night', .55), 6); a, b, an = q1.at(7) - .06, q1.at(10) - .06, a1.at(0) - .02; g = t - an; k = out_back(ramp(t, an, an + .34), 1.6) if g > 0 else 0; up = out_back(ramp(u, .0, .28), 1.2); rot = -.17 * k + .012 * math.sin(t * 4) * (1 - min(1, k)); py = lerp(900, 640, up); r = 122
    A_ = 348; lx, rx = 540 - A_ * math.cos(rot), 540 + A_ * math.cos(rot); ly, ry = py - A_ * math.sin(rot), py + A_ * math.sin(rot); look = 0 if t < a else -1.3 if t < b else 1.3 if t < q1.t1 + .15 else 1.2 * math.sin((t - q1.t1) * 4.4)
    with Cam(c, 1.0 + .03 * u / d, 540, 860, 0, shake(t, an + .10, 9)):
        out_there(c, V, t, 190, 112, dfin=66); h = 150
        def ov(c): pass
        bust_in(c, t, V, r, 860, hands=((-1.18, (py - 860 + (h / 360) * (ly - py)) / r), (1.18, (py - 860 + (h / 360) * (ry - py)) / r)), marks=5, mood='calm' if g < 0 else 'happy', look=(look if g < 0 else 1, -.7)); line(c, [(lx + 120, lerp(ly, py, .33)), (rx - 120, lerp(ry, py, .33))], 46, INK); line(c, [(lx + 120, lerp(ly, py, .33)), (rx - 120, lerp(ry, py, .33))], 25, rgb('53618C'))
        for q in (-1, 1): c.new_path(); c.arc(540 + q * h, py + q * h * math.tan(rot), r * .30, 0, 2 * math.pi); fill_stroke(c, nt(EMBER, .95), r * .10)
        blade(c, -1, lx - 6, ly, 'A', 'HARD', lambda c, x, y: splat(c, x, y, 92, t), EMBER, out_back((t - a) / .28, 1.5), bad=max(0, g)); blade(c, 1, rx + 6, ry, 'B', 'SLOW', lambda c, x, y: snail(c, x - 4, y + 8, 92), TEAL, out_back((t - b) / .28, 1.5) * (1 + .10 * k), good=max(0, g - .06))
        if q1.t1 - .02 < t < an: lap_ring(c, 540, 430, 100, ramp(t, q1.t1, an - .02), 3, t)
    vignette(c, .45)
def waves_(c, x, y, a0, a1, u, n=4, col=PAPER, r0=90, dr=120):
    """Sound on its way through the water."""
    for i in range(n): q = (u * 1.5 + i / n) % 1; c.new_path(); c.arc(x, y, r0 + dr * n * q, a0, a1); c.set_source_rgba(*col, .85 * (1 - q) * clamp(q * 6)); c.set_line_width(15 - 8 * q); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def s_hear(c, t, u, d):
    """Every splash is a doorbell."""
    P = day('dusk', 'night', .5); h1 = a1.at(6) - .06; ear = ease(ramp(t, a1.at(2), a1.at(4))); x0, y0 = 850, 570; dp = 60 * max(0, math.sin((t - h1) * 5 + 1.57)) if t > h1 - .3 else 60
    with Cam(c, punch(u, .04) + .06 * u / d, 500, 860):
        below(c, t, 570, P, sun=(700, .6)); paddle(c, x0 - 110, 570 - 210 + dp * .4, 640, .95, .95, 1.5); splash(c, x0 + 40, 574, (t - h1) if t > h1 else 0, 1.1, 5); bubbles(c, x0 + 40, 800, t, 12, tall=210, size=18, spread=60, seed=6); waves_(c, x0 + 30, y0 + 30, 1.9, 3.0, u, 4) if t > h1 - .5 else None
        shark(c, 400, 1030 + 8 * math.sin(t * 2), 860, t, look=(.9, -1.0), mouth=.08, ear=ear, wide=.3 * ear, brow=1, lit=.94, wag=.6)
    z = out_back((t - h1) / .2, 1.9); (c.save(), c.translate(400, 440), c.rotate(-.08), text(c, 'SPLASH', 0, 40, 124 * max(.05, z), PAPER, stroke=17), c.restore()) if t > h1 else None
    vignette(c, .45)
def s_trouble(c, t, u, d):
    """What it hears."""
    P = day('dusk', 'night', .5); a = a1.at(8) + .06; k = out_back((t - a) / .26, 1.6); tr = t > a1.at(13) - .05
    with Cam(c, punch(u, .05) + .06 * u / d, 480, 900):
        below(c, t, 250, P, sun=(700, .6)); x, y = 590, 610; w = .16 * math.sin(t * 26)
        if k > .02:
            with Cam(c, max(.02, k), 900, 330): bubble(c, x, y, 760, 400, (930, 300), 80); c.save(); c.translate(x + 150 + 12 * math.sin(t * 22), y + 22); c.rotate(w); fish(c, 0, 0, 330, t * 3, -1, mouth=.8); c.restore(); text(c, 'HELP!', x - 190, y - 40 + 8 * math.sin(t * 17), 116, EMBER, stroke=0); text(c, 'HELP!', x - 196, y + 90 + 8 * math.sin(t * 17 + 2), 116, EMBER, stroke=0)
        shark(c, 330, 1130 + 8 * math.sin(t * 2.4), 1060, t, look=(.7, -1.1), mouth=.30 + .35 * abs(math.sin(t * 8)) * tr, grin=1, tongue=1.0 * tr, brow=1, wide=.35 * tr, lit=.95, wag=.7)
    vignette(c, .45)
def s_dinnerout(c, t, u, d):
    """Dinner looks relieved."""
    V = View(turning(330, 60, u), 60, 850, 6, day('dusk', 'night', .72), 6); k = ease(ramp(u, .10, .95)); hy = lerp(1010, 560, k); hx = 800; r = 122
    with Cam(c, punch(u, .04) + .04 * u / d, 560, 860):
        out_there(c, V, t, 200, 118, dfin=66)
        def catch(c):
            line(c, [(hx, hy), (hx + 4 * math.sin(t * 5), hy + 620)], 10, INK); line(c, [(hx, hy), (hx + 4 * math.sin(t * 5), hy + 620)], 4, rgb('F0D9B8'))
            for i in range(3): yy = hy + 150 + 185 * i; sw = .12 * math.sin(t * 6 + i * 1.3); c.save(); c.translate(hx + 10 * math.sin(t * 5 + i), yy); c.rotate(math.pi / 2 * (1 if i % 2 else -1) * .0 + sw); fish(c, (34 if i % 2 else -34), 0, 235, t + i, 1 if i % 2 else -1, look=.2, mouth=.2 + .3 * abs(math.sin(t * 5 + i))); c.restore()
            [drops(c, hx, hy + 200 + 180 * i, 90, t + i * .3, 4) for i in range(3)]
        bust_in(c, t, V, r, 830, x=470, hands=((-1.4, 2.6), ((hx - 470) / r, (hy - 830) / r)), marks=10, mood='smug', look=(1.2, -.3 + .6 * (1 - k)), over=catch)
    vignette(c, .45)

# ---------------- midnight ----------------
def s_mid(c, t, u, d):
    """Hundreds of them."""
    V = View(turning(346, 30, u), 60, 770, 34, day('night'), 12); k = ease(ramp(t, mid.t0 - .05, mid.at(1) + .10)); n = int(lerp(20, 502, k)); w = t * 9
    with Cam(c, 1.10 - .06 * ease(u / d), 540, 1000):
        out_there(c, V, t, 210, 118, sink=.10, foam=.16, dfin=64); bow(c, t, .93, 185); hx, hy = 760 + 12 * math.sin(w), 1190 + 16 * math.cos(w * 1.3); sleeve(c, (1160, 1640), (hx + 40, hy + 30), 170, 1, nt(TEAL, .9), nt(EMBER, .9)); marker(c, hx - 70, hy + 118, 200, .42, .9); c.save(); c.translate(hx, hy); c.rotate(-.5); oval(c, 0, 0, 52, 40); c.restore(); fill_stroke(c, nt(EMBER, .9), 13)
    lapboard(c, n, lerp(58, 30, k), out_back((t - mid.t0 + .02) / .28, 1.5), 540, 440 + shake(t, mid.at(1), 14), .92); vignette(c, .5)
def s_thirty(c, t, u, d):
    """Twice as fast, and he has to look up a little."""
    V = View(turning(342, 30, u), 50, 730, 40, day('night'), 12); xf = V.x(SHARK); a = mid.at(6) - .04
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 860):
        out_there(c, V, t, 240, 132, sink=.18, foam=.22, dfin=70); bust_in(c, t, V, 128, 860, marks=165, mood='tired', look=(clamp((xf - 540) / 380, -1.4, 1.4), -.8))
    z = out_back((t - a) / .26, 1.9); (text(c, '30 SECONDS', 540, 440, 132 * max(.05, z), SUN, stroke=19) if t > a else None); vignette(c, .5)
def s_closer(c, t, u, d):
    """He paddles and paddles."""
    V = View(turning(310, 30, u), 60, 850, 34, day('night'), 12); a = mid.at(12) - .06; z = out_back((t - a) / .28, 1.7)
    with Cam(c, 1.04 + .03 * u / d, 540, 1000):
        out_there(c, V, t, 230, 110, sink=.30, foam=.22, dfin=60); st_ = math.sin(t * 4.2); back_in(c, 540, 1000 + 5 * st_, 100, t, .92, ((-1.85, 1.9 - .6 * st_), (1.85, 1.9 + .6 * st_)), .10 * st_, 120, .34 * st_); [ripples(c, 540 + q * 400, 1330, t + (0 if q > 0 else .6), 90, 2, .25, .7, 1.5, FOAM) for q in (-1, 1)]
    pill(c, 'STILL 1 MILE', 540, 420, 76, z, rgb('8E3324')) if t > a else pill(c, '1 MILE', 540, 420, 76, out_back((u - .25) / .28, 1.6), rgb('17405A')); vignette(c, .5)
def s_dizzy(c, t, u, d):
    """Instead of little birds."""
    V = View(turning(350, 26, u), 70, 700, 50, day('night', 'late', .3), 14); r = 168; x, y = 540 + 10 * math.sin(t * 2.2), 800; a = dizzy.at(3) - .06; tl = .09 * math.sin(t * 2.2)
    orbit = [(t * 2.4 + i * 2 * math.pi / 5, i) for i in range(5)]
    def fins(c, front):
        for an, i in orbit:
            if (math.sin(an) > 0) == front: sc = 74 * (1 + .28 * math.sin(an)); fin(c, x - 330 * math.cos(an), y - 210 + 62 * math.sin(an), sc, t + i, .95, 1 if math.sin(an) < 0 else -1, wake=0, tail=False)
    with Cam(c, punch(u, .05) + .05 * u / d, 540, 820, rot=.02 * math.sin(t * 2.2)):
        out_there(c, V, t, 200, 112, sink=.24, foam=.28, dfin=66); fins(c, False); kayak_front(c, t, lambda c: bustv(c, x, y, r, t, hands=((-1.5, 2.7), (1.5, 2.7)) if t < a else ((-2.0, 1.5), (2.0, 1.5)), bends=(1, -1) if t < a else (-1, 1), mood='woozy' if t < a else 'calm', tilt=tl, look=(0, 0), lit=.92), .92, 175, y=70); spiral_eyes(c, x, y + 70 + 6 * math.sin(t * 1.5), r, t, tl); fins(c, True)
    vignette(c, .5)

# ---------------- a pig ----------------
def s_pig(c, t, u, d):
    """It comes from below."""
    V = View(turning(20, 17.3, u), 64, 760, 58, day('late'), 21); a = pig_.at(5) - .08; k = out_back((t - a) / .28, 1.6)
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 900):
        out_there(c, V, t, 200, 110, sink=.30, foam=.36, dfin=62); kayak_side(c, 420, 930, 640, t, rot=.03, lit=.90, marks=0, him=lambda c: rider(c, t, .90, hands=((-1.5, 1.7), (1.25, .02)), mood='scared', look=(.6, 1.2), lean=.10))
        for i, (w_, x, y, s, r) in enumerate((('OINK', 330, 1110, 96, -.10), ('GRONK', 560, 1180, 74, .08), ('SNORT', 250, 1200, 60, .05))):
            q = ramp(u, .16 + .30 * i, .62 + .30 * i); (c.save(), c.translate(x + 14 * math.sin(t * 5 + i), y + 80 * (1 - ease(q))), c.rotate(r), c.push_group(), text(c, w_, 0, 0, s, rgb('FFB3C4'), stroke=13), c.pop_group_to_source(), c.paint_with_alpha(clamp(q * 2.5)), c.restore()) if q > 0 else None
        think(c, 770, 560, 230, 190, (560, 800), k); pig(c, 750, 580, 118 * max(.05, k), t, abs(math.sin(t * 7))) if k > .1 else None
    vignette(c, .52)
def s_ocean(c, t, u, d):
    """Nothing for miles. The rim of the sea bends up on both sides."""
    V = View(turning(330, 17.3, u), 150, 760, 120, day('late'), 21); k = ease(u / d)
    with Cam(c, 1.16 - .16 * k, 540, 1000):
        out_there(c, V, t, 96, 58, sink=.30, foam=.45, dfin=36, crest=.7)
        for i in range(6): r = 170 + 150 * i; c.save(); c.translate(540, 1075 + 26 * i); c.scale(1, .20); c.new_path(); c.arc(0, 0, r, t * -.9 + i, t * -.9 + i + 4.4); c.restore(); c.set_source_rgba(*FOAM, .26 - .025 * i); c.set_line_width(4 + i); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        kayak_side(c, 540, 1075, 210, t, lit=.92, name='', him=lambda c: rider(c, t, .92, mood='shock', look=(1.2 * math.sin(t * 2.4), .3)))
    q = pig_.t1 + .42; (c.save(), c.translate(560, 1170 + 20 * (1 - ease(ramp(t, q, q + .4)))), c.rotate(-.05), text(c, 'oink', 0, 0, 64, mix(rgb('FFB3C4'), rgb('0E3850'), 1 - clamp((t - q) * 5)), stroke=9), c.restore()) if t > q else None
    vignette(c, .6)

# ---------------- ten seconds ----------------
def s_ten(c, t, u, d):
    """Now it goes by over his head."""
    V = View(turning(346, 10, u), 60, 690, 110, day('late'), 36); xf = V.x(SHARK); m = minute(t)
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 900, 4 * noise(t * 5), 3 * noise(t * 6, 2)):
        out_there(c, V, t, 220, 128, sink=.42, foam=.72, dfin=70); bust_in(c, t, V, 118, 950, marks=190, hands=((-1.75, 2.35), (1.75, 2.35)), mood='scared', look=(clamp((xf - 540) / 380, -1.4, 1.4), -1.3), tilt_=-.09)
    lapboard(c, laps(max(m, 1680)) if t > four.at(1) else laps(m), 10 if t > four.at(3) - .06 else 17, out_back((u + .06) / .26, 1.4), 540, 412, .80); vignette(c, .5)
def sweep(c, t, t0, marks, face_=False, tod='late'):
    """One pass at 36 degrees a second: the fin crosses the middle at t0, the lighthouse 14 degrees later."""
    V = View(SHARK - 36 * (t - t0), 60, 640, 116, day(tod), 36); v = lambda q: math.exp(-((t - q) * 5) ** 2)
    with Cam(c, 1.04, 540, 900, 4 * noise(t * 5), 3 * noise(t * 6, 2)):
        out_there(c, V, t, 300, 190, sink=.40, foam=.75, dfin=84)
        if face_: xs, xl = V.x(SHARK), V.x(LIGHT); x = xs if t < t0 + .24 else xl; bust_in(c, t, V, 128, 930, marks=195, hands=((-1.75, 2.35), (1.75, 2.35)), mood='shock', look=(clamp((x - 540) / 330, -1.5, 1.5), -1.4), tilt_=.10 * clamp((x - 540) / 400, -1, 1))
        else: bow(c, t, .92, 210)
    vignette(c, .5)
def s_pass1(c, t, u, d): sweep(c, t, four.at(5) + .12, 210)
def s_pass2(c, t, u, d): sweep(c, t, four.at(7) + .12, 215, True)

# ---------------- three ----------------
def s_three(c, t, u, d):
    """He is hanging out of his seat."""
    V = View(turning(314 + 120 * 1.15, 3, u), 110, 600, 130, day('late', 'blue', .55), 120); m = minute(t); k = ramp(t, six.t0, six.at(3)); w = math.sin(t * 21)
    with Cam(c, punch(u, .05) + .05 * u / d, 540, 900, 7 * noise(t * 9), 6 * noise(t * 10, 2)):
        out_there(c, V, t, 150, 104, sink=.50, foam=1.0, dfin=70, blur=True); bust_in(c, t, V, 120, 940, marks=200, hands=((-2.15, 1.9 + .1 * w), (1.6, 2.3)), mood='shock' if u > .9 else 'scared', look=(1.3 * math.sin(t * 6.28 / 3 * 2), -.9), tilt_=-.17 + .02 * w)
        R = random.Random(int(t * 15)); [line(c, [(x, y), (x + R.uniform(140, 420), y)], R.uniform(3, 8), FOAM, R.uniform(.15, .5)) for x, y in [(R.uniform(-200, W), R.uniform(300, 1200)) for _ in range(16)]]
    lapboard(c, laps(max(m, 1800)) if t > six.at(1) else laps(m), 3 if t > six.at(3) - .06 else 8, out_back((u + .06) / .26, 1.4), 540, 412 + shake(t, six.at(3), 16), .80, hot=t > six.at(3) - .06); vignette(c, .48)
def s_radar(c, t, u, d):
    """The sign has never seen anything like it."""
    V = View(turning(314 + 120 * (six.at(9) - six.at(5) + .10), 3, u), 110, 640, 120, day('late', 'blue', .62), 120); a = six.at(7) - .06; v = lerp(14, 143, ease(ramp(t, six.at(5) - .1, a + .30))) - (1 if int(t * 9) % 3 == 0 and t > a + .3 else 0); xf = V.x(SHARK); fl = math.exp(-((xf - 540) / 260) ** 2)
    with Cam(c, punch(u, .05) + .05 * ease(u / d), 540, 900, 6 * noise(t * 9), shake(t, a + .3, 14)):
        out_there(c, V, t, 150, 130, sink=.50, foam=1.0, dfin=80, blur=True); radar(c, 540, 1165, 500, v, t, .98, max(fl, .5 + .5 * math.sin(t * 24) if t > a + .3 else 0))
    vignette(c, .46)
def s_mako(c, t, u, d):
    """The record holder is doing its best."""
    b = six.at(18) - .06; cx, cy, R0 = 540, 800, 360; bg_ = day('blue'); ang = lambda v: math.pi + math.pi * v / 100; v = 46 + .9 * math.sin(t * 31) + .6 * math.sin(t * 53) - 46 * (1 - ease(ramp(u, 0, .40)))
    with Cam(c, punch(u, .04) + .04 * u / d, 540, 860, 3 * noise(t * 12)):
        lgrad(c, 0, 0, 0, H, ((0, '0F5C74'), (.5, '0B4058'), (1, '052233'))); c.rectangle(-60, -60, W + 120, H + 120); c.fill(); R = random.Random(5)
        for i in range(34): y = R.uniform(0, H); L_ = R.uniform(120, 480); x = W + 500 - (t * R.uniform(1500, 2900) + R.uniform(0, 3000)) % (W + 1500); line(c, [(x, y), (x + L_, y)], R.uniform(3, 9), FOAM, R.uniform(.08, .30))
        c.new_path(); c.arc(cx, cy, R0 + 52, math.pi, 2 * math.pi); c.line_to(cx + R0 + 52, cy + 74); c.line_to(cx - R0 - 52, cy + 74); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('10131F'), 20, PAPER)
        for v0, v1, col in ((0, 46, 'FFC23D'), (46, 100, '3A4468')): c.new_path(); c.arc(cx, cy, R0 - 14, ang(v0), ang(v1)); c.set_source_rgb(*rgb(col)); c.set_line_width(34); c.set_line_cap(cairo.LINE_CAP_BUTT); c.stroke()
        hot = clamp((t - b) * 6)
        for i in range(0, 101, 10): a = ang(i); q = i == 50; line(c, [(cx + (R0 - 44) * math.cos(a), cy + (R0 - 44) * math.sin(a)), (cx + (R0 + 8) * math.cos(a), cy + (R0 + 8) * math.sin(a))], 8 if not q else 8 + 8 * hot, mix(PAPER, EMBER, hot if q else 0)); (text(c, str(i), cx + (R0 - 92) * math.cos(a), cy + (R0 - 92) * math.sin(a) + 18, 46, PAPER) if i in (10, 30, 70, 90) else None)
        a = ang(v); line(c, [(cx, cy), (cx + (R0 - 60) * math.cos(a), cy + (R0 - 60) * math.sin(a))], 30, INK); line(c, [(cx, cy), (cx + (R0 - 60) * math.cos(a), cy + (R0 - 60) * math.sin(a))], 15, EMBER); c.new_path(); c.arc(cx, cy, 36, 0, 2 * math.pi); fill_stroke(c, PAPER, 14); text(c, 'FASTEST SHARK: 46 MPH', cx, cy + 60, 56, SUN); z = max(.02, out_back((t - six.at(13) - .5) / .28, 1.5)) * (1 + .22 * math.exp(-max(0, t - b) * 5) * (t > b)); c.new_path(); c.arc(cx, cy - R0 - 40, 70 * z, 0, 2 * math.pi); fill_stroke(c, PAPER, 8 * z); c.new_path(); c.arc(cx, cy - R0 - 40, 56 * z, 0, 2 * math.pi); c.set_source_rgb(*rgb('E8283C')); c.set_line_width(15 * z); c.stroke(); text(c, '50', cx, cy - R0 - 40 + 25 * z, 72 * z, INK)
        shark(c, 540 + 10 * noise(t * 9), 1070 + 10 * math.sin(t * 13), 720, t, look=(.6, -1.2), mouth=.55, tongue=1, worry=.75, sweat=1, speed=26, goggles=True, col='4A7FC4', wide=.2)
    vignette(c, .42)
def s_good(c, t, u, d):
    """There is no room left. And then he looks up."""
    V = View(turning(20, 3, u), 100, 470, 140, day('blue'), 120); a = good.at(3) - .02; k = ease(ramp(t, a, a + .25)); r = 168; x, y = 540, 800; lk = (0, lerp(1.4, 0, k)); wd = t > a + .18
    def him(c):
        bustv(c, x, y, r, t, hands=((-1.7, 2.6), (1.7, 2.6)), mood='shock' if wd else 'tired', look=(1.4 * math.sin((t - a - .3) * 5) if wd else 0, lk[1] if not wd else 0), tilt=.04 * math.sin(t * 5), lit=.95)
        for i, (px, py, rot, n, s_) in enumerate(((-.66, .50, .3, 5, .15), (.50, .44, -.2, 5, .15), (-.75, 2.35, 0, 10, .26), (.14, 2.35, 0, 10, .26), (-.80, 3.0, 0, 10, .26), (.14, 3.0, 0, 10, .26))): c.save(); c.translate(x + px * r, y + py * r); c.rotate(rot); tallies(c, n, 0, 0, 2, r * s_, 4 + i, INK, r * s_ * .16); c.restore()
        c.save(); c.translate(x, y); tallies(c, 10, -r * .74, -r * 1.12, 2, r * .20, 9, INK, r * .034); tallies(c, 5, r * .34, -r * 1.06, 1, r * .20, 10, INK, r * .034); c.restore(); c.save(); c.translate(x + r * 1.02, y - r * .16); c.rotate(-1.05); marker(c, 0, 0, 120, 0, .95); c.restore()
    with Cam(c, 1.0 + .16 * ease(u / d), 540, 820, 5 * noise(t * 9), 4 * noise(t * 10, 2)):
        out_there(c, V, t, 160, 108, sink=.5, foam=1.0, dfin=74, blur=True); kayak_front(c, t, him, .95, 215, y=60)
    vignette(c, .44)

# ---------------- the sun ----------------
TL = sun.at(7) + .11      # the sun stands at the left edge of the picture now, and again three seconds later
RATE = 129      # degrees a second: a lap is just under three seconds now
def az_sun(t): return SUNRISE + 75 - RATE * (t - TL)
def dawn_view(t, hz=500, curve=150, fov=180): return View(az_sun(t), fov, hz, curve, day('blue', 'dawn', ease(ramp(t, sun.t0, sun.at(3)))), 120)
def s_sunup(c, t, u, d):
    """Gold, over the edge of the water."""
    V = View(SUNRISE + 66 - RATE * (t - sun.at(1) - .02), 150, 640, 130, day('blue', 'dawn', ease(ramp(t, sun.t0, sun.at(3)))), RATE); up = ease(ramp(t, sun.at(1) - .1, sun.at(4))); k = out_back(ramp(t, sun.at(3) - .1, sun.at(3) + .2), 1.4); r = 104
    with Cam(c, 1.06 - .06 * ease(u / d), 540, 980):
        out_there(c, V, t, 130, 92, sink=.5, foam=1.0, sunh=(SUNRISE, lerp(-10, 78, up), 78), glint=SUNRISE, dfin=60, beam=0, blur=True); back_in(c, 540, 1010, r, t, 1.0, ((lerp(-1.6, -1.9, k), lerp(2.4, -.9, k)), (lerp(1.6, 1.9, k), lerp(2.4, -.9, k))), .03 * math.sin(t * 9), 210)
    vignette(c, .30)
def s_lr(c, t, u, d):
    """The sun does not do that."""
    V = dawn_view(t, 610, 128); sx = V.x(SUNRISE); on = -200 < sx < W + 200; lr = clamp((sx - 540) / 420, -1.3, 1.3) if on else 1.3 if t < TL + 2.2 else -1.3; m1, m2 = sun.at(9), sun.at(13); mood = 'happy' if t < m1 - .15 else 'calm' if t < m1 + .35 else 'shock'
    with Cam(c, 1.0 + .10 * ease(u / d), 540, 850, 3 * noise(t * 7), 0):
        out_there(c, V, t, 130, 92, sink=.5, foam=1.0, sunh=(SUNRISE, 64, 66), glint=SUNRISE, dfin=60, beam=0, blur=True); r = 132; x, y = 540, 900
        bust_in(c, t, V, r, y, marks=215, hands=((-1.6, 2.5), (1.6, 2.5)), mood=mood, look=(lr, -.7), tilt_=.10 * lr, halo=False)
        if on: a = math.atan2(-330, sx - x); c.save(); c.rectangle(x - r, y - r * .22, 2 * r, r * 1.3); c.clip(); c.new_path(); c.arc(x, y + 5, r * .93, 0, 2 * math.pi); c.clip(); lgrad(c, x + r * (1 if sx > x else -1), 0, x - r * (1 if sx > x else -1), 0, ((0, (1, 1, .85), .42), (.5, (1, 1, .85), 0), (.5, (.30, .10, .35), 0), (1, (.30, .10, .35), .26))); c.paint(); c.restore()
    vignette(c, .30)

# ---------------- the drain ----------------
def s_shark(c, t, u, d):
    """It has been swimming on the spot all night. The lighthouse behind it does not move at all."""
    P = day('dawn'); V = View(307, 60, 640, 0, P, 0); w = noise(t * 9)
    with Cam(c, punch(u, .05) + .06 * ease(u / d), 560, 900, 5 * w, 0):
        sky_(c, V, t, 1, None, 0); isle(c, 420, 644, 225, t, P, 0, 0); lgrad(c, 0, 640, 0, H, ((0, 'CFF3E4'), (.10, '7FD6CC'), (.45, '2A9CA8'), (1, '0B4C62'))); c.rectangle(-300, 640, W + 600, H); c.fill(); R = random.Random(6)
        for i in range(60): y = 660 + 1200 * R.random() ** 1.1; L_ = R.uniform(120, 620); x = W + 600 - (t * R.uniform(1700, 3300) + R.uniform(0, 3000)) % (W + 1500); line(c, [(x, y + 18 * math.sin(x * .004 + i)), (x + L_, y + 18 * math.sin((x + L_) * .004 + i))], R.uniform(3, 12), FOAM, R.uniform(.12, .55))
        line(c, [(-60 + 36 * i, 640 + 9 * math.sin(i * .9 - t * 16)) for i in range(36)], 14, FOAM, .95); bubbles(c, 60, 1000, t, 16, tall=300, size=20, spread=150, seed=3, speed=1.3)
        shark(c, 560 + 14 * noise(t * 7), 862 + 16 * math.sin(t * 9), 900, t, look=(-1.5, 1.0), mouth=.75, tongue=1, worry=1, sweat=1, speed=30, wide=1); [puff(c, 418 - 46 * i - 30 * ((t * 2 + i * .3) % 1), 644 - 8 * math.sin(t * 20 + i), 24 - 5 * i, FOAM, .85 - .2 * i) for i in range(4)]
    vignette(c, .36)
def top_isle(c, x, y, s):
    """The island from the air at sunrise: the shadow says what it is."""
    c.save(); c.translate(x, y); c.scale(s, s); R = random.Random(3); n = 72; f = lambda a: 1 + .13 * math.sin(2 * a + .6) + .09 * math.sin(3 * a + 2) + .05 * math.sin(7 * a) + .025 * math.sin(17 * a + 1); P = [(math.cos(i * 2 * math.pi / n) * f(i * 2 * math.pi / n) * 1.02, math.sin(i * 2 * math.pi / n) * f(i * 2 * math.pi / n) * .60) for i in range(n)]
    for k, col, a in ((1.24, FOAM, .30), (1.14, FOAM, .55), (1.07, rgb('8F8577'), 1), (1.0, rgb('B9AE8E'), 1), (.90, rgb('6E9160'), 1)): poly(c, [(px * k, py * k) for px, py in P]); fillc(c, col, a)
    for i in range(16): a = R.uniform(0, 6.28); k = R.uniform(1.02, 1.16); c.new_path(); c.arc(math.cos(a) * f(a) * 1.02 * k, math.sin(a) * f(a) * .60 * k, R.uniform(.02, .05), 0, 2 * math.pi); fillc(c, '6E665C')
    line(c, [(.12, .02), (-1.70, .17)], .12, (.02, .12, .14), .40); line(c, [(-1.66, .167), (-1.86, .185)], .19, (.02, .12, .14), .40)
    for i in range(46):
        px, py = R.uniform(-.92, -.02), R.uniform(-.42, .40)
        if (px + .1) ** 2 + (py / .58) ** 2 < .62 and not (abs(py - .05) < .09 and px > -.28):
            q = R.uniform(.055, .095); line(c, [(px, py), (px - .20, py + .03)], q, (.02, .12, .14), .26); c.new_path(); [c.line_to(px + math.cos(j * math.pi / 7) * (q if j % 2 else q * .55), py + math.sin(j * math.pi / 7) * (q if j % 2 else q * .55)) for j in range(14)]; c.close_path(); fillc(c, '1F5A4A' if i % 3 else '2C6E57')
    line(c, [(.24, .02), (.50, -.04), (.62, -.02)], .030, rgb('D8CBA4')); rr(c, .42, -.27, .30, .20, .01); fill_stroke(c, rgb('C9574A'), .022); line(c, [(.42, -.17), (.72, -.17)], .016, INK)
    for r, col in ((.150, 'F7F1E6'), (.115, 'D8413C'), (.075, 'F7F1E6'), (.045, 'FFE08A')): c.new_path(); c.arc(.12, .02, r, 0, 2 * math.pi); (fill_stroke(c, rgb(col), .022) if r > .14 else fillc(c, col))
    c.restore()
def s_drain(c, t, u, d):
    """From the boat, all the way up."""
    P = day('dawn'); a = end.at(6) - .10; k = ease(ramp(t, a - .05, a + 1.75)); sn = TOTAL - .42; dv = ease(ramp(t, sn, TOTAL - .04)); z = math.exp(lerp(math.log(6.2), math.log(1.0), k)) * (1 - .10 * ramp(t, a + 1.75, sn)) * math.exp(2.6 * dv); cx, cy = 540, 940
    c.save(); c.translate(cx, cy); c.scale(z, z); c.rotate(.0); topwater(c, t, -.02 * u, P, 1.30, 0, 0, .0); w = Whirl(0, 0, 520, 1.0, .9, t * 1.35); w.draw(c, t, P, n=80); piglet(c, -470, -640, 74, t, P, .5); piglet(c, 455, 560, 92, t, P, 2.0); piglet(c, -420, 640, 60, t, P, 4.0); top_isle(c, -70, -742, 200); [puff(c, 62 - 24 * ((t * 3 + i / 5) % 1), -540 + 9 * math.sin(i * 2 + t * 17), 13 * (1 - .6 * ((t * 3 + i / 5) % 1)), FOAM, .8 * (1 - (t * 3 + i / 5) % 1)) for i in range(5)]; shark_top(c, 150, -520, 205, .20 + .05 * math.sin(t * 5), t, speed=26)
    kayak_top(c, 0, 0, 100, -2.094 * t, 1.0, t, 180, stroke_=t * 3); c.restore(); soft(c, cx, cy, 700 * z, 700 * z, (0, .02, .05), .0)
    c.save(); c.set_operator(cairo.OPERATOR_SOFT_LIGHT); lgrad(c, W, 300, 0, H, ((0, 'FFE2A0', .85), (.5, 'FFE2A0', .20), (1, '06324A', .55))); c.paint(); c.restore()
    if dv > .5: wash(c, (0, .01, .03), ramp(dv, .5, 1.0))
    vignette(c, .34)

SHOTS = [(0, s_fin), (hook.at(4) + .02, s_ring), (hook.at(6) - .08, s_first), (call.t0 - .08, s_dusk), (call.at(8) - .10, s_dinner), (lap.t0 - .08, s_lap), (lap.at(6) - .08, s_hundred), (lap.at(12) - .10, s_never), (title.t0 - .06, s_title),
         (q1.t0 - .08, s_island), (q1.at(6) - .16, s_paddle), (a1.at(1) - .08, s_hear), (a1.at(7) - .10, s_trouble), (fish_.t0 - .08, s_dinnerout), (mid.t0 - .10, s_mid), (mid.at(3) - .08, s_thirty), (mid.at(8) - .08, s_closer), (dizzy.t0 - .08, s_dizzy),
         (pig_.t0 - .10, s_pig), (pig_.at(6) - .10, s_ocean), (four.t0 - .08, s_ten), (four.at(5) - .22, s_pass1), (four.at(7) - .30, s_pass2), (six.t0 - .08, s_three), (six.at(5) - .10, s_radar), (six.at(13) - .08, s_mako), (good.t0 - .08, s_good),
         (sun.t0 - .10, s_sunup), (sun.at(5) - .06, s_lr), (end.t0 - .08, s_shark), (end.at(5) - .10, s_drain)]
STARTS = [a for a, _ in SHOTS] + [TOTAL]

def draw(c, t):
    c.set_source_rgb(*rgb('04121C')); c.paint(); SUNNY[0] = ease(ramp(t, sun.at(1) - .1, sun.at(3) + .2))
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore()
    if f is s_drain: night_clock(c, minute(t), M0, M1, 1 - ease(ramp(t, end.at(8) - .1, end.at(8) + .3)))
    elif f is not s_title: night_clock(c, minute(t), M0, M1, 1.0, math.exp(-((t - sun.t0 - .2) * 2.2) ** 2) * 1.4)
    draw_caption(c, CH, t, CAP_Y, hide=('title',))
    if sun.t0 - .10 <= t < sun.t0 + .04: wash(c, (1, .97, .86), .55 * (1 - (t - sun.t0 + .10) / .14))

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2), '; laps at midnight, four, six, sunrise:', laps(1440), laps(1680), laps(1800), laps(1823))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/ep12_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
