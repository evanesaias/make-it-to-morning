"""Long 1: snowed in at a mountain cabin. Seven nights, four bundles of firewood, and a guest book that stops on night five."""
import sys
import widescreen
from mountain import *
from longform import *
from longform import week_row

CARD = 1.45      # how long a chapter card stands before its line starts
PLAN = [('hook1', .10, .12), ('hook2', .08, .45), ('title', .40, 1.70),
        ('n1a', CARD, .35), ('n1b', .08, .35), ('n1c', .10, 1.15), ('n1d', .10, .15), ('r1', .35, .75), ('n1e', .08, .55), ('q1', .20, 1.75), ('a1', 0, .25), ('n1f', .15, .35), ('n1g', .10, 1.50),
        ('n2a', CARD, .55), ('q2', .10, 1.70), ('n2b', .05, .30), ('r2a', .35, .70), ('n2c', .08, .45), ('r2b', .25, 1.00), ('a2', .10, .45), ('n2d', .10, 1.50), ('n2e', .10, 1.60),
        ('n3a', CARD, .55), ('n3b', .15, .75), ('r3', .45, .80), ('n3c', .10, .35), ('q3', .10, 1.45), ('a3', 0, .40), ('n3d', .15, 1.00), ('n3e', .20, .60), ('n3f', .30, .60), ('n3g', .15, 1.40),
        ('n4a', CARD, .40), ('n4b', .15, .30), ('r4', .40, .95), ('n4c', .10, .40), ('q4', .10, 1.65), ('a4', 0, .55), ('n4d', .15, 1.55), ('n4e', .10, 1.05), ('n4f', .40, 1.60),
        ('n5z', CARD, 1.20), ('n5a', .20, .65), ('n5b', .15, .45), ('n5c', .10, .45), ('n5d', .30, .40), ('n5e', .45, 1.00), ('n5f', .15, .75), ('q5', .30, 3.10), ('n5g', .10, .65), ('a5', .15, .45), ('n5h', .10, 1.00),
        ('n5i', .90, 5.20), ('n5j', .10, .45), ('n5k', .10, .55), ('n5l', .35, 1.50),
        ('n6a', CARD, .40), ('q6', .10, 1.85), ('a6', 0, .45), ('n6b', .10, .35), ('n6c', .25, 1.10), ('n6c2', .10, .70), ('n6d', .10, .45), ('n6e', .30, .35), ('n6f', .10, .60), ('n6g', .10, 3.10), ('n6h', .30, 1.40),
        ('n7a', CARD, .80), ('n7b', .20, .50), ('q7', .20, 2.40), ('n7c', .10, .80), ('n7d', .10, 1.20), ('n7e', .30, 1.70), ('n7f', .30, 2.20),
        ('n8a', .30, .60), ('n8b', .30, 2.70), ('n8c', .15, .30), ('r8a', .30, .65), ('n8d', .15, .60), ('r8a2', .15, .40), ('n8d2', .10, .55), ('n8e', .20, .95), ('r8b', .40, .60), ('r8c', .20, .60), ('n8f', .30, 1.45), ('r8d', .30, .90),
        ('n8g', .20, .30), ('n8h', .15, 1.60), ('n8i', .20, 1.10), ('end', .50, 7.60)]
L, TOTAL = timeline('L1', PLAN)
A = lambda k, i: L[k].at(i)          # when word i of line k starts
S0 = lambda k: L[k].t0
S1 = lambda k: L[k].t1
CS = {n: S0(k) - CARD for n, k in enumerate(('n1a', 'n2a', 'n3a', 'n4a', 'n5z', 'n6a', 'n7a'), 1)}   # when each chapter card comes up
CH = [ch for ch in caption_chunks(L) if not (ch['key'] == 'end' and ch['t0'] > A('end', 4) - .3)]     # the last question is written big in the picture

# ---------------- helpers of this film ----------------
class Mir:
    """with Mir(c, x): everything is mirrored left to right about x."""
    def __init__(s, c, x): s.c, s.x = c, x
    def __enter__(s): s.c.save(); s.c.translate(s.x, 0); s.c.scale(-1, 1); s.c.translate(-s.x, 0); return s.c
    def __exit__(s, *a): s.c.restore()
def he(c, x, y, s, left=False, **k):
    """The hero on his feet, facing right or left."""
    if left:
        with Mir(c, x): return hero(c, x, y, s, **k)
    return hero(c, x, y, s, **k)
def walk(t, k=.13, up=.05, v=7.0): p = t * v; return ((-k * math.cos(p), -up * max(0, math.sin(p))), (k * math.cos(p), -up * max(0, -math.sin(p))))
def ext(c, t, tod, depth=.3, roof=.4, lit=1.0, fire=0.0, x=1000, y=850, s=900, smk=1.0, amt=0.0, slab=0.0, door=0.0, trees=(0, 1, 2, 3, 4, 5), wind=1.0, near=True, pan=0, ice=.5):
    """The clearing with the cabin."""
    blit(c, peaks(tod), -190 + pan * .35, -80); P = TOP[tod]
    for i, (tx, ty, ts) in enumerate(((250, 760, 420), (90, 840, 560), (1700, 770, 460), (1850, 880, 640), (480, 720, 280), (1530, 716, 260))):
        if i in trees: snow_pine(c, tx + pan * (.6 + ts / 1600), ty, ts, P, i)
    cabin_out(c, x + pan, y, s, t, lit, depth, roof, smk, tod, ice, fire, door, wind, slab=slab)
def spark4(c, x, y, r, a=1.0):
    c.new_path()
    for i in range(8): q = r if i % 2 == 0 else r * .26; an = i * math.pi / 4; c.line_to(x + math.sin(an) * q, y - math.cos(an) * q)
    c.close_path(); fillc(c, SUN_L, a)
def bubble(c, x, y, w, h, tail=(0, 60), col=PAPER, lw=11):
    c.new_path(); r = min(w, h) * .36; x0, y0, x1, y1 = x - w / 2, y - h / 2, x + w / 2, y + h / 2
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2); c.line_to(x + tail[0] * .3 + 26, y1); c.line_to(x + tail[0], y1 + tail[1]); c.line_to(x + tail[0] * .3 - 26, y1); c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, col, lw)
def tick_(c, x, y, r, k=1.0):
    with Cam(c, max(.01, k), x, y): c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, rgb('39C46D'), r * .18); line(c, [(x - r * .48, y + r * .02), (x - r * .12, y + r * .38), (x + r * .50, y - r * .38)], r * .28, PAPER)
def cross_(c, x, y, r, k=1.0, w=.36):
    for wd, col in ((w * r + r * .22, INK), (w * r, EMBER)): q = r * max(0, k); line(c, [(x - q, y - q), (x + q, y + q)], wd, col); line(c, [(x + q, y - q), (x - q, y + q)], wd, col)
PX, PY, PWD, PHT = (500, 1420), 486, 800, 580      # the two panels of an A or B
def duel(c, t, ta, tb, tm, t_ans, right, panels, labels, y=PY):
    """A or B in widescreen: two pictures side by side. ta, tb: when they come in; tm: when the 3-2-1 starts; t_ans: when the answer lands;
    right: 0, 1, -1 for neither, None for a question without an answer. panels: draw(c, t) in a space of 800 x 580 around (0, 0)."""
    done = t >= t_ans and right is not None
    for i in (0, 1):
        t0 = (ta, tb)[i]
        if t < t0: continue
        k = out_back((t - t0) / .32, 1.2); x = PX[i]; yy = lerp(y + 900, y, k); z, rot = 1.0, (-.012, .012)[i]; u = ease((t - t_ans) / .22) if done else 0
        if done: z, rot = (1 + .045 * out_back((t - t_ans) / .3, 2.2), rot * (1 - u)) if i == right else (1 - .06 * u, rot + (-.035, .035)[i] * u)
        with Cam(c, z, x, yy, rot=rot):
            rr(c, x - PWD / 2, yy - PHT / 2 + 14, PWD, PHT, 40); c.set_source_rgba(0, 0, 0, .38); c.fill()
            rr(c, x - PWD / 2, yy - PHT / 2, PWD, PHT, 40); c.save(); c.clip_preserve(); c.set_source_rgb(*rgb('1A2050')); c.fill(); c.translate(x, yy); panels[i](c, t); c.restore()
            if done and i != right: rr(c, x - PWD / 2, yy - PHT / 2, PWD, PHT, 40); c.set_source_rgba(.07, .07, .20, .60 * u); c.fill()
            rr(c, x - PWD / 2, yy - PHT / 2, PWD, PHT, 40); c.set_source_rgb(*INK); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(*PAPER); c.set_line_width(12); c.stroke()
            w = tw(labels[i], 50) + 84; rr(c, x - w / 2, yy + PHT / 2 - 50, w, 88, 40); fill_stroke(c, PAPER, 11); text(c, labels[i], x, yy + PHT / 2 + 13, 50, INK)
            bx, by = x - PWD / 2 + 38, yy - PHT / 2 + 36; c.arc(bx, by, 52, 0, 2 * math.pi); fill_stroke(c, (EMBER, TEAL)[i], 12); text(c, 'AB'[i], bx, by + 24, 66, PAPER)
            if done and i != right: cross_(c, x, yy - 20, 92, out_back((t - t_ans - .05) / .2, 2))
            if done and i == right: tick_(c, x + PWD / 2 - 40, yy - PHT / 2 + 40, 66, out_back((t - t_ans - .03) / .24, 2.4))
    if tm <= t < t_ans:
        u = (t - tm) / (t_ans - tm); n = max(1, 3 - int(u * 3)); fr = (u * 3) % 1
        with Cam(c, 1 + .18 * (1 - ease(fr * 2.5)), CX, y):
            c.arc(CX, y, 76, 0, 2 * math.pi); fill_stroke(c, INK, 7, PAPER); c.new_path(); c.arc(CX, y, 63, -math.pi / 2, -math.pi / 2 + 2 * math.pi * max(.001, 1 - u)); c.set_line_width(14); c.set_source_rgb(*SUN); c.stroke(); text(c, str(n), CX, y + 31, 90, PAPER)
def fade_in(c, u, d=.25, col=(.02, .02, .06)): wash(c, col, 1 - ease(u / d)) if u < d else None

if __name__ == '__main__' and len(sys.argv) < 2:
    pr = 0
    for k, _, _ in PLAN: o = L[k]; print(f"{k:6s} {o.t0:7.2f} {o.t1:7.2f}  " + ' '.join(f'{i}:{w[0]}' for i, w in enumerate(o.words)))
    print('TOTAL', round(TOTAL, 1), f'{int(TOTAL // 60)}:{int(TOTAL % 60):02d}')
