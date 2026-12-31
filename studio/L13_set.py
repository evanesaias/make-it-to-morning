"""Long 13: what every shot uses. The clock and GUESTS in the corners (`hud13`), the board as the card of a night (`card13`), the lobby, the room, the basement and the boiler room as they are at second t (`lob`, `room`, `cell`, `den`: board, snow outside and inside, heart, lamps come from L13_base), memories, small diagrams, spring."""
import sys
import widescreen
from snowviews import *
from L13_base import *
from longform import fact_tag
def hud13(c, t, a=1.0):
    if a < .01: return
    c.push_group(); hm, ap = fmt(minute13(t)); lab = night13(t); w1, w2, w3 = tw(lab, 40), tw(hm, 40), tw(ap, 24); wd_ = 32 + w1 + 24 + 26 + w2 + 7 + w3 + 30; rr(c, 44, 34, wd_, 68, 34); c.set_source_rgba(*INK, .80); c.fill(); x = 44 + 32; text(c, lab, x, 82, 40, SUN, align='l'); x += w1 + 24; c.rectangle(x, 50, 4, 36); fillc(c, (1, 1, 1), .28); x += 26; text(c, hm, x, 82, 40, PAPER, align='l'); text(c, ap, x + w2 + 7, 82, 24, SUN, align='l')
    k = max(i for i, f in enumerate(FLIPS) if f[0] <= t); cell = cells13(t)[3][NC - 1] if 'GUESTS' in FLIPS[k][1][3] else (guests13(t),) * 2 + (1.0,); chip13(c, cell, hot=1.0 if t > T_FIVE - .1 else 0.0); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
CARDC = {1: ('5A3A78', 'D9739A'), 2: ('7C92C0', 'CBD8EE'), 3: ('0B1238', '2A3C78'), 4: ('3A2140', '9A5A58'), 5: ('3E5AA6', 'B9CCF0')}
def card13(c, u, t, n):
    """The board fills the picture and turns to the new day."""
    a, b = CARDC[n]; g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *rgb(a)); g.add_color_stop_rgb(1, *rgb(b)); c.set_source(g); c.paint(); [line(c, [(x - 13 * math.cos(q), y - 13 * math.sin(q)), (x + 13 * math.cos(q), y + 13 * math.sin(q))], 4, (1, 1, 1), .10) for i, (x, y) in enumerate((x + 60 * (r % 2), 50 + r * 120) for r in range(9) for x in range(20, 1980, 120)) for q in (0, 1.05, 2.1)]
    z = 1.0 + .035 * min(1, u / 4.5); talking = max(talk(k, t) for k in ('c7', 'c9', 'c14', 'c16'))
    with Cam(c, z, 960, 470): board13(c, 960, 462, 1330, cells13(t), glow_=.35); 
    on = 1.0 if any(S0(k) - .15 < t < S1(k) + .1 for k in ('c7', 'c9', 'c14', 'c16')) else .2
    with light13('warm13'): voice13(c, 1752, 880, 190, on, t, 1.0 if n == 5 else 0.0, talk=talking)
    fade_in(c, u, .10, (1, 1, 1) if n > 1 else (.02, .02, .06))
# ---------------- the rooms at second t ----------------
def lob(c, t, tod='dim13', cam=(1300, 540, 1.0), **k):
    on = 1.0 if any(o.who == 'hotel' and o.t0 - .15 < t < o.t1 + .1 for o in L.values()) else 0.0; tk = max([talk(q, t) for q in L if L[q].who == 'hotel' and S0(q) <= t < S1(q)] or [0.0]); sh = shake13(t); cam = (cam[0] + 14 * sh * math.sin(t * 61), cam[1] + 11 * sh * math.sin(t * 53), cam[2])
    d = dict(cells=cells13(t), ft=feet13(t), beat=beat13(t), voice=on, talk_=tk, sock=1.0 if t > T_SOCK + .3 and t < T_APR else 0.0, ins=insnow13(t), minute=int(minute13(t)), sky='sun13' if CS[6] <= t < T_APR else 'storm13'); d.update(k); lobby13(c, t, tod, cam, **d)
def room(c, t, tod='dim13', cam=(960, 540, 1.0), **k): d = dict(beat=beat13(t)); d.update(k); room13(c, t, tod, cam, **d)
def cell(c, t, cam=(1100, 540, 1.0), **k):
    sh = shake13(t); cam = (cam[0] + 16 * sh * math.sin(t * 61), cam[1] + 13 * sh * math.sin(t * 53), cam[2]); d = dict(beat=beat13(t), note=CS[2] < t < CS[4], sign=1.0 if t > S0('n4c') + 2.2 else 0.0, ins=.42 * insnow13(t)); d.update(k); cellar13(c, t, cam, **d)
def den(c, t, cam=(960, 540, 1.0), **k):
    d = dict(beat=beat13(t), breath=lambda q: math.sin((q - B3) * 2 * math.pi / PER)); d.update(k); den13(c, t, cam, **d)
def seat13(c, x, y, s, t, chair=True, lan=True, mug=False, **face):
    """He in the big red armchair, facing us. (x, y): the floor under it."""
    if chair: rr(c, x - s * .52, y - s * 1.12, s * 1.04, s * .98, s * .20); fs(c, 'C8423E', s * .035); rr(c, x - s * .40, y - s * .52, s * .80, s * .30, s * .10); fs(c, 'E0605A', s * .035); [(line(c, [(x + k * s * .38, y - s * .1), (x + k * s * .38, y)], s * .07, inkk())) for k in (-1, 1)]; rr(c, x - s * .50, y - s * .32, s * 1.0, s * .22, s * .06); fs(c, 'C8423E', s * .035)
    r = sit(c, x, y - s * .28, s * .92, t, **face)
    if chair: [(rr(c, x + k * s * .47 - s * .11, y - s * .66, s * .22, s * .56, s * .10), fs(c, 'D9524C', s * .035)) for k in (-1, 1)]
    if mug: mx, my = x + s * .47, y - s * .66; rr(c, mx - s * .07, my - s * .15, s * .13, s * .15, s * .02); fs(c, 'FFF6E6', s * .022); c.new_path(); c.arc(mx + s * .075, my - s * .075, s * .042, -1.5, 1.5); c.set_source_rgb(*inkk()); c.set_line_width(s * .022); c.stroke()
    if lan: lantern13(c, x - s * .78, y - s * .10, s * .26, t)
    return r
# ---------------- small things ----------------
def job13(c, x, y, s, n=0, new=0.0, rot=-.03):
    """KEEP THE SNOW OUT, and one gold star for every night."""
    with At(c, x, y, s, rot):
        rr(c, -.60, -.38, 1.2, .76, .03); fs(c, 'FFFDF6', .018); rr(c, -.15, -.43, .30, .09, .02); c.set_source_rgba(.75, .85, .95, .8); c.fill(); text(c, 'KEEP THE SNOW OUT', 0, -.17, .125, Q('2A2F55')); line(c, [(-.5, -.10), (.5, -.10)], .010, Q('B9C3E4'))
        for i in range(5):
            px = -.44 + .22 * i; rr(c, px - .085, -.01, .17, .17, .02); c.set_source_rgb(*inkk()); c.set_line_width(.012); c.stroke(); text(c, str(i + 1), px, .27, .085, Q('8A93B4')); k = 1.0 if i < n - 1 else popk(new, .25, 2.0) if i == n - 1 else 0
            if k > .02: c.save(); c.translate(px, .075); c.scale(k, k); c.rotate(.5 * (1 - min(1, k))); c.new_path(); [c.line_to(math.sin(j * math.pi / 5) * (.11 if j % 2 == 0 else .048), -math.cos(j * math.pi / 5) * (.11 if j % 2 == 0 else .048)) for j in range(10)]; c.close_path(); fs(c, 'FFC23D', .014); c.restore()
def cloudbubble13(c, x, y, w, h, tail, k=1.0, draw=None, t=0.0, col='FFFDF6'):
    """What he imagines, or remembers. tail: his head."""
    if k < .03: return
    with Cam(c, k, tail[0], tail[1]):
        P_ = [(x + w * .5 * math.cos(a), y + h * .5 * math.sin(a), min(w, h) * (.20 + .03 * math.sin(i * 2.3 + t))) for i, a in enumerate(np.linspace(0, 2 * math.pi, 15)[:-1])]; [(disc(c, a, b, r + 10), fillc(c, INK)) for a, b, r in P_]; oval(c, x, y, w * .5 + 8, h * .5 + 8); fillc(c, INK); [(disc(c, a, b, r), fillc(c, col)) for a, b, r in P_]; oval(c, x, y, w * .5, h * .5); fillc(c, col); [(disc(c, lerp(tail[0], x, q), lerp(tail[1], y, q) + 6 * math.sin(t * 2 + q * 9), r), fill_stroke(c, rgb(col), 9, INK)) for q, r in ((.16, 15), (.30, 24))]
        if draw: c.save(); c.new_path(); [(c.new_sub_path(), c.arc(a, b, r - 3, 0, 7)) for a, b, r in P_]; c.new_sub_path(); c.save(); c.translate(x, y); c.scale(w * .5, h * .5); c.arc(0, 0, 1, 0, 7); c.restore(); c.clip(); draw(c); c.restore()
def boilerface13(c, x, y, s, t=0.0):
    """The boiler the way he imagines it: round, warm and glad to see him."""
    with At(c, x, y, s): glow(c, 0, -.5, 1.0, rgb('FF9A4A'), .55); [(line(c, [(a, -1.0), (a * 1.5, -1.3)], .14, inkk()), line(c, [(a, -1.0), (a * 1.5, -1.3)], .08, Q('B9763E'))) for a in (-.25, .25)]; rr(c, -.42, -1.06, .84, 1.06, .30); fs(c, '6E8AC0', .04); [(disc(c, k * .17, -.66, .10), fill_stroke(c, (1, 1, 1), .03, inkk()), disc(c, k * .17, -.66 + .02 * math.sin(t * 2), .045), fillc(c, inkk())) for k in (-1, 1)]; sv(c, 'M-.26 -.44 C-.20 -.16 .20 -.16 .26 -.44 Z'); fs(c, 'FF8A3C', .035); [flame(c, -.11 + .11 * i, -.27, .13, t, .95, i) for i in range(3)]; [(oval(c, k * .31, -.50, .06, .04), fl8(c, 'F08A90', .8)) for k in (-1, 1)]; [line(c, [(k * .28, 0), (k * .28, .06)], .08, inkk()) for k in (-1, 1)]
def pin13(c, x, y, s, k=1.0):
    if k > .02:
        with At(c, x, y, s * k): sv(c, 'M0 0 C-.10 -.30 -.42 -.48 -.42 -.82 C-.42 -1.32 .42 -1.32 .42 -.82 C.42 -.48 .10 -.30 0 0 Z'); fs(c, 'E8503E', .08, 1); disc(c, 0, -.82, .17); fillc(c, PAPER)
def utah13(c, x, y, s, k=1.0):
    """The state, laid on the table like a cookie."""
    with At(c, x, y, s): poly(c, [(-.5, -.62), (.10, -.62), (.10, -.36), (.5, -.36), (.5, .66), (-.5, .66)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('F2B27A'), .035, INK); poly(c, [(-.30, -.50), (-.12, -.46), (-.10, -.26), (-.24, -.24)]); fillc(c, '7FC4F0'); [poly(c, [(.02 + .10 * i, -.10 + .08 * (i % 2)), (.10 + .10 * i, -.26 + .08 * (i % 2)), (.18 + .10 * i, -.10 + .08 * (i % 2))]) or fill_stroke(c, PAPER, .014, INK) for i in range(3)]; text(c, 'UTAH', -.02, .42, .24, INK)
def beam13(c, x0, y0, x1, y1, w0, w1, a, col='FFE2A0'):
    """A beam of sun from (x0, y0) to (x1, y1)."""
    if a < .01: return
    n = math.hypot(x1 - x0, y1 - y0); nx, ny = -(y1 - y0) / n, (x1 - x0) / n; c.save(); c.set_operator(cairo.OPERATOR_SCREEN); g = cairo.LinearGradient(x0, y0, x1, y1); g.add_color_stop_rgba(0, *rgb(col), .85 * a); g.add_color_stop_rgba(1, *rgb(col), .30 * a); poly(c, [(x0 + nx * w0, y0 + ny * w0), (x1 + nx * w1, y1 + ny * w1), (x1 - nx * w1, y1 - ny * w1), (x0 - nx * w0, y0 - ny * w0)]); c.set_source(g); c.fill(); c.restore()
def meadow13(c, t, hz=560, seed=2):
    """April: grass, the last snow, flowers."""
    with light13('april13'):
        sky13(c, 'april13', hz + 80, t, 4, 7); drift13(c, hz - 120, 'april13', 70, -200, 2140, 3, 2, 0, 40, 900, .5); poly(c, [(1240, hz - 190), (1500, hz - 330), (1660, hz - 230), (1790, hz - 290), (2060, hz - 130), (2060, hz - 60), (1240, hz - 100)]); fillc(c, 'FFFFFF', .9); drift13(c, hz, 'april13', 40, -200, 2140, 5, 1, 0, 40); drift13(c, hz + 120, 'april13', 30, -200, 2140, 8, 0, 0, 40); R = random.Random(seed)
        for i in range(90): x, y = R.uniform(-40, 1960), hz + 60 + 470 * R.random() ** .8; s = 7 + (y - hz) * .022; col = R.choice(('FFD34E', 'FFFFFF', 'F2578A', '9A6FD0', 'FFD34E')); w = 3 * math.sin(t * 2 + i); line(c, [(x, y), (x + w, y - s * 2.4)], max(2, s * .30), rgb('2E8C5E')); [(disc(c, x + w + s * .62 * math.cos(a), y - s * 2.4 + s * .62 * math.sin(a), s * .46), fillc(c, col)) for a in np.linspace(0, 5.03, 5)]; disc(c, x + w, y - s * 2.4, s * .36); fillc(c, 'FFB02E' if col != 'FFD34E' else 'E8862E')
if __name__ == '__main__':
    def draw(c, t):
        i = int(t)
        if i < 5: card13(c, 2.0, CS[i + 1] + 3.5, i + 1)
        elif i == 5: lob(c, 5.0, 'dark13', (1500, 540, .82), lamp=0, actors=lambda c: seat13(c, 1700, 960, 330, 5.0, mood='calm', look=(-.8, -.2))); hud13(c, 5.0)
        elif i == 6: meadow13(c, 1); [cubw13(c, 700 + 200 * k, 900, 170, 1.0, ph=k) for k in range(3)]
        elif i == 7: c.set_source_rgb(.3, .4, .6); c.paint(); job13(c, 500, 400, 700, 2, 1); utah13(c, 1400, 480, 500); pin13(c, 1420, 420, 120); cloudbubble13(c, 960, 800, 500, 300, (300, 950), draw=lambda c: boilerface13(c, 960, 920, 260))
    stills(draw, range(8), 'out/L13_set.jpg', 4, .5)
