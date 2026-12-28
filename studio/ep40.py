"""Episode 40. A guided tour for bison. Forty-three of them stand around a tent, and the old cow who leads the tour explains what is in there: a wild human. Twenty-five yards, no petting, and if its arm goes up with a little light on the end, your tail goes up like a question mark, and the answer is no. At 3:12 AM the smallest one is missing. Somebody with a light walks right through the middle of the herd and ties the tent shut. "Why can he go so close?" "He asked." In the morning the human holds up a thumb. Facts: facts_ep40.md
For people who watch twice: the calf has the phone in its mouth from 3:13 on; the third of the four pictures on it; everybody in the last line has met him before (Nights 5, 8, 14, 27, 28, 30, 34).
python3 ep40.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots"""
import sys
from assets_bison import *
from assets_poles import folk26, face26
from assets_ash import darkarm39
from assets_moose import moose_front
from assets_wolf import wolf_sit
from assets_river import beaver28
from assets_eye import pel34
from assets_tent import goat30
from assets_bin import crow27
from assets_camp import bear_stand, bear_head
from assets_rattle import pdog35
from follow import night_tag, follow_button

NIGHT = 40
PLAN = [('hook', .10, .16), ('pet', .10, .10), ('no', .14, .42), ('title', .30, .42), ('calm', .12, .36), ('fast', .12, .14), ('half', .12, .42), ('hoof', .14, .42), ('arm', .14, .55), ('count', .26, 4.55), ('pass', .10, 3.75), ('why', .10, .20), ('ask', .12, 1.15), ('sun', .28, .42), ('likes', .12, .14), ('meas', .14, .42), ('tour', .14, 3.10), ('next', .12, 1.75)]
L, TOTAL = timeline('ep40', PLAN); TOTAL = round(TOTAL * 30) / 30; SAY['guide'] = SAY['guide2'] = rgb('8FE6C0'); SAY['calf'] = SAY['calf2'] = rgb('FF9A5C'); CH = caption_chunks(L); CH = [ch for ch in CH if ch['key'] != 'title']
hook, pet, no, title, calm, fast, half, hoof, arm, count, pass_, why, ask, sun, likes, meas, tour, next_ = [L[k] for k, _, _ in PLAN]
M0, M1 = 1301, 1777      # 9:41 PM, 5:37 AM: the middle of June
CLOCK = clock([(0, 1301), (no.t1, 1302), (title.t0, 1302.9), (calm.t0 - .1001, 1303), (calm.t0 - .10, 1310), (calm.t1, 1311.9), (fast.t0 - .1001, 1312), (fast.t0 - .10, 1324), (half.t1, 1325.9), (hoof.t0 - .1001, 1326), (hoof.t0 - .10, 1342), (hoof.t1, 1344.9), (arm.t0 - .1001, 1345), (arm.t0 - .10, 1378), (arm.t1, 1381.9), (count.t0 - .2001, 1382), (count.t0 - .20, 1632), (pass_.t0, 1633.5), (why.t0, 1636), (ask.t1, 1638.9), (sun.t0 - .2001, 1639), (sun.t0 - .20, 1777), (sun.t1, 1779), (likes.t0, 1781), (meas.t1, 1782.9), (tour.t0 - .1001, 1783), (tour.t0 - .10, 1790), (tour.t1 + 2.2, 1794), (next_.t0, 1797), (TOTAL, 1799)])
START = {}; _now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def here(x): return x - START[_now[0]]
def lm(t, a, b, k=1.0): return k * math.exp(-(t - a) * b) if t > a else 0
def cam(c, z, x, y, dx=0, dy=0, rot=0): return Cam(c, z, x, y, dx, dy, rot)
def blink_(u, *ts): return 1.0 if any(a < u < a + .11 for a in ts) else 0.0
def tk(l, t): return talk_amt(l, t)
DU, NI, LA, DA, DY = [TOD40[k] for k in ('dusk', 'night', 'late', 'dawn', 'day')]
STAR = 'dusk'

# ---------------- the tour ----------------
def s_look(c, t, u, d):
    """Forty-three of them, and one in charge."""
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 640, 900):
        meadow40(c, t, 'dusk', dx=60, pool=(790, 985, 640, 1)); herdrow40(c, t, 882, (330, 452, 566, 676, 912, 1020, 1118), .52, seed=1, s=150)
        tent40(c, 790, 992, 372, t, .72, 1, shade=lambda c_, w, h: shadowman40(c_, w, h, t, z=1.25, arms=((-2.0, 3.0), (1.75, 1.0)), tilt=.05 * math.sin(t * 3), item=lambda c, r, col: marsh40(c, r * 1.75, r * 1.0, r * .75, r * .35, r * .5)))
        spr40(c, 'back', 1010, 1660, 600, .66, 0, tail=0); bison40(c, -52, 1500, 720, t, 1, .82, guide=True, talk=tk(hook, t), look=(.7, 0), lid=.40, blink=blink_(u, .9)); calf40(c, 640, 1690, 250, t, 1, .84, look=(.6, -.6), ears=.4, tail=.25 + .25 * math.sin(t * 7), nod=-.3); fore40(c, t, 1760, 'dusk')
    vignette(c, .34)
def _top40(c):
    c.set_source_rgb(*rgb('1A3146')); c.paint(); R = random.Random(2)
    for i in range(1500): x, y = R.uniform(0, 1700), R.uniform(0, 1700); a = R.uniform(0, 6.28); k = R.uniform(6, 18); line(c, [(x, y), (x + k * math.cos(a), y + k * math.sin(a))], R.uniform(1.5, 3.4), mix(rgb('2C4A5E'), rgb('14263A'), R.random()), .8)
    for i in range(60): x, y = R.uniform(0, 1700), R.uniform(0, 1700); oval(c, x, y, 4, 4); fillc(c, ('C9B0D8', 'E8D9A0', 'D8E4F0')[i % 3], .6)
def s_ring(c, t, u, d):
    """Exactly."""
    q = on(hook, 3) - .02; k = ease(ramp(u, q, q + .34)); z = lerp(1.0, .93, ease(u / d)); rot = .05 * u
    with cam(c, z, 540, 800, rot=rot):
        c.rectangle(-500, -500, 2200, 1000); fillc(c, '1A3146'); put40(c, once40('top', 1700, 1700, _top40, False), -310, -60); c.rectangle(-400, 1600, 2000, 600); fillc(c, '1A3146'); glow(c, 540, 800, 560, rgb('FFB04A'), .30); [soft(c, 540 + 420 * math.cos(a), 800 + 420 * math.sin(a), 70, 70, (0, .02, .06), .25) for a in [i * 6.283 / 26 for i in range(26)]]
        for i in range(43):
            inn = i < 25; a = (i * 6.283 / 25 + .125) if inn else ((i - 25) * 6.283 / 18 + .30); r = 418 if inn else 548 + 12 * math.sin(i * 2.1)
            if inn and i == 7: btop40(c, 540 + (r - 34) * math.cos(a), 800 + (r - 34) * math.sin(a), 84, a + math.pi, .85, calf=True, sway=.10 * math.sin(t * 4))
            else: btop40(c, 540 + r * math.cos(a), 800 + r * math.sin(a), 146, a + math.pi, .80, i, guide=i == 6, sway=.05 * math.sin(t * 1.4 + i))
        ttop40(c, 540, 800, 126); a = 6.283 * 19 / 25 + .125 + .125; dashes40(c, (540 + 74 * math.cos(a), 800 + 74 * math.sin(a)), (540 + 322 * math.cos(a), 800 + 322 * math.sin(a)), k, 9, SUN, 26)
    pill(c, '25 YARDS', 700, 610, 76, out_back(ramp(u, q + .12, q + .34), 1.7), INK, SUN); vignette(c, .40)
def camper40(c, x, y, r, t, burnt=0.0, chew=0.0, eat=0.0, look=(0, 0), mood='calm', wave=0.0, blink=0.0, **k):
    """Him in the door of his tent, with a marshmallow."""
    hx, hy = lerp(1.25, .62, eat), lerp(1.9, 1.25, eat); H1 = (x + r * hx, y + r * hy); bust(c, x, y, r, t, hands=((-.95, 2.6) if wave < .05 else (-1.75, .1 - .25 * math.sin(t * 13) * wave), (hx, hy)), mood=mood, look=look, pack=False, blink=blink, talk=.30 * abs(math.sin(t * 9)) * chew, **k); marsh40(c, H1[0] + r * .1, H1[1] + r * .15, x + r * lerp(1.55, .42, eat), y + r * lerp(.62, .52, eat), r * .36, burnt, 0)
def s_wild(c, t, u, d):
    """Through binoculars."""
    q = on(hook, 8) - .02; sx, sy = 9 * math.sin(t * 2.1) + 4 * math.sin(t * 5.3), 7 * math.sin(t * 1.7 + 1); w = u > q + .16
    with cam(c, lerp(1.10, 1.0, ease(ramp(u, 0, .4))), 540, 850, sx, sy):
        meadow40(c, t, 'dusk', dx=-60, dy=60, pool=(540, 1160, 900, 1)); tent40(c, 540, 1180, 1150, t, .85, 1, open_=1, inside=lambda c_, w_, h_: (camper40(c_, 0, -h_ * .37, 92, t, .5, 1.0 if not w else 0, 1.0 if not w else .2, (0, .3) if not w else (0, 0), 'calm' if not w else 'shock'), led40(c_, -120, -10, 78)))
    binoc40(c, t); rr(c, 474, 446, 132, 52, 14); fillc(c, (0, 0, 0), .55); text(c, '25 YD', 540, 484, 34, rgb('8FF0A0')); [line(c, [(540 - 34 * k, 850), (540 - 62 * k, 850)], 5, rgb('8FF0A0'), .7) for k in (-1, 1)]; [line(c, [(540, 850 - 34 * k), (540, 850 - 62 * k)], 5, rgb('8FF0A0'), .7) for k in (-1, 1)]
def led40(c, x, y, s):
    """His lamp: batteries, no flame, because nothing that burns belongs in a tent."""
    glow(c, x, y - s * .5, s * 2.6, SUN_L, .8); c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.arc(0, -.98, .22, math.pi, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(.09); c.stroke(); rr(c, -.28, -.92, .56, .74, .10); fill_stroke(c, rgb('FFF6CC'), .08); [line(c, [(q, -.80), (q, -.30)], .07, SUN) for q in (-.12, 0, .12)]; rr(c, -.34, -.24, .68, .24, .07); fill_stroke(c, TEAL, .08); rr(c, -.26, -1.02, .52, .14, .05); fill_stroke(c, TEAL, .07); c.restore()
def s_pet(c, t, u, d):
    """It is so small. It is so warm."""
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 820):
        meadow40(c, t, 'dusk', dx=-160, dy=-120); [spr40(c, 'front', x, 1500, 760, .50, n) for x, n in ((60, 8), (1020, 4))]; cface40(c, 540, 860, 206, t, look=(0, -.12), talk=tk(pet, t), lit=.90, ears=.5 + .3 * math.sin(t * 5), tilt=.10 * ease(ramp(u, .15, .6)), spark=1.3, lid=0, wide=.25)
        glow(c, 540, 1500, 700, rgb('FFB04A'), .22)
    vignette(c, .36)
def s_no(c, t, u, d):
    """She has been asked before."""
    q = on(no, 0); sh = 26 * math.sin((u - q) * 9.5) * math.exp(-(u - q) * 2.2) if u > q else 0
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 820):
        meadow40(c, t, 'dusk', dx=160, dy=-120); spr40(c, 'front', 60, 1560, 700, .46, 1); spr40(c, 'front', 1030, 1530, 700, .46, 7); bface40(c, 540 + sh, 864, 212, t, guide=True, talk=tk(no, t), look=(-.05, .30), lid=.52, lit=.90, blink=blink_(u, q + .42), tilt=sh * .0012)
    vignette(c, .36)
def s_title(c, t, u, d):
    """What he sees, when he looks up."""
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 1100):
        c.rectangle(-100, -100, W + 200, H + 200); lgrad(c, 0, 0, 0, H, ((0, '060920', 1), (.55, '101A44', 1), (1, '060A1C', 1))); c.fill(); R = random.Random(12)
        rows = [(900, 118, 9, 40), (985, 150, 8, 0), (1090, 196, 7, 70), (1225, 262, 5, 10)]
        n = 0
        for y, s_, m, off in rows:
            for i in range(m + 1):
                x = -30 + off + (W + 60) * i / m + 16 * math.sin(n * 2.3); k = ramp(u, .02 + .012 * n, .10 + .012 * n); (eyes40(c, x, y, s_, t, n, k) if k > .01 else None); n += 1
        for k in (-1, 1): path(c, ('M', 540 + k * 640, 300), ('C', 540 + k * 520, 700, 540 + k * 470, 1300, 540 + k * 455, 2000), ('L', 540 + k * 900, 2000), ('L', 540 + k * 900, 300), 'Z'); lgrad(c, 540 + k * 420, 0, 540 + k * 620, 0, ((0, 'C8602C', 1), (1, '6E2A2A', 1))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke()
        c.save(); c.translate(540, 1530); bust_back40(c, 0, 0, 168, t); c.restore()
    kd = ease(ramp(u, .02, .20)); c.rectangle(0, 0, W, 960); lgrad(c, 0, 0, 0, 960, ((0, (.02, .03, .09), .55 * kd), (.8, (.02, .03, .09), .35 * kd), (1, (.02, .03, .09), 0))); c.fill(); (title_words(c, u - .12, 640) if u > .12 else None); vignette(c, .36)
def bust_back40(c, x, y, r, t, tilt=0.0, lit=.95, look=0.0):
    """Him from behind, warm light on his back."""
    lw = r * .115; path(c, ('M', x - r * 1.18, y + r * 6), ('C', x - r * 1.22, y + r * 1.9, x - r * 1.02, y + r * 1.16, x, y + r * 1.02), ('C', x + r * 1.02, y + r * 1.16, x + r * 1.22, y + r * 1.9, x + r * 1.18, y + r * 6), 'Z'); fill_stroke(c, mt(TEAL, lit), lw, mink(lit)); rr(c, x - r * .62, y + r * .86, r * 1.24, r * .42, r * .2); fill_stroke(c, mix(mt(TEAL, lit), INK, .22), lw * .9); head(c, x, y, r, face=False, halo=False, tilt=tilt)

# ---------------- know your humans ----------------
def s_board(c, t, u, d):
    """There is a board for everything in a park."""
    q = [on(calm, 2) - .04, on(calm, 5) - .02, on(calm, 7) - .02]
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 780):
        meadow40(c, t, 'night', dx=-120); woodboard40(c, 540, 800, 900, 620, .92, 500); text(c, 'KNOW YOUR HUMANS', 540, 584, 82, rgb('FFE9B8'), stroke=10); [know40(c, x, 850, i, ramp(u, q[i], q[i] + .18), t) for i, x in enumerate((250, 540, 830))]
        spr40(c, 'back', 150, 1790, 560, .56, 1); spr40(c, 'back', 930, 1800, 560, .56, 7); fore40(c, t, 1720, 'night')
    vignette(c, .34)
def s_walks(c, t, u, d):
    """Every summer."""
    Q = [0.0, on(calm, 12) - .05, on(calm, 16) - .05]
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 850):
        c.rectangle(-100, -100, W + 200, H + 200); fillc(c, '7A5238'); R = random.Random(5); [line(c, [(-100, y), (W + 100, y + R.uniform(-8, 8))], 6, INK, .22) for y in range(0, 1960, 130)]; [line(c, [(-100, y + R.uniform(0, 100)), (W + 100, y + R.uniform(0, 100))], 3, INK, .10) for y in range(0, 1960, 40)]
        for i, (x, y, w, r) in enumerate(((310, 620, 440, -.09), (778, 690, 440, .07), (540, 900, 500, -.035))): polaroid40(c, x, y, w, r, ramp(u, Q[i], Q[i] + .20), closer40(i), ('JUNE', 'JULY', 'AUGUST')[i])
    vignette(c, .40)
def s_fast(c, t, u, d):
    """In the background the answer falls over a rope."""
    q = on(fast, 1); f = ease(ramp(u, q, q + .22)); x = lerp(520, 636, ramp(u, 0, q))
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 640, 960):
        meadow40(c, t, 'night', dx=40, pool=(440, 1000, 600, 1)); herdrow40(c, t, 880, (30, 150, 700, 830, 950, 1070), .46, seed=4, s=140); tent40(c, 400, 1000, 380, t, .62, 1, open_=1)
        c.save(); X, Y = x + 40 * f, 1046; c.translate(X, Y); c.rotate(1.50 * f); hero(c, 0, 0, 176, feet=((-.10 + .1 * math.sin(u * 16), -.03), (.10 - .1 * math.sin(u * 16), 0)) if f < .1 else ((-.02, 0), (.13, -.05)), hands=((-.18, .02), (.22, .0)) if f > .1 else ((-.14, .14), (.17, .12)), mood='shock' if f > .1 else 'calm', pack=False); c.restore(); (snowpuff40(c, X + 96, Y, u - q - .20) if f > .9 else None)
        calf40(c, 250, 1560, 380, t, 1, .84, look=(.5, -.4), talk=tk(fast, t), ears=.6, tail=.3 + .2 * math.sin(t * 6)); spr40(c, 'back', 1010, 1860, 620, .56, 4); fore40(c, t, 1740, 'night')
    vignette(c, .36)
def snowpuff40(c, x, y, u):
    if u > 0: [puff(c, x + 70 * math.cos(a) * out_cubic(u * 2.2), y - 34 * abs(math.sin(a)) * out_cubic(u * 2.2), 20 * (1 - u * .8), rgb('8FA08A'), .6 * clamp(1 - u * 1.6)) for a in [i * .7 for i in range(9)]]
def s_half(c, t, u, d):
    """A thousand and one hundred pounds, against six and a half of him."""
    q = on(half, 1) + .10; k = out_back(ramp(u, q - .16, q + .06), 1.2); a = lerp(.13, -.13, k); land = max(0, u - q); hop = 90 * max(0, math.sin(min(math.pi, land * 9))) if u > q else 0
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900, 0, 10 * math.sin(land * 50) * math.exp(-land * 9) if u > q else 0):
        meadow40(c, t, 'night', dx=100); c.rectangle(-60, 1160, W + 120, 1000); fillc(c, '14243E'); [line(c, [(x, 1160), (x + 8, 1140)], 5, rgb('37566E')) for x in range(0, W, 46)]; fore40(c, t, 1560, 'night', 3, 90)
        poly(c, [(540 - 80, 1168), (540 + 80, 1168), (540, 1030)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('E8A13A'), 13); c.save(); c.translate(540, 1030); c.rotate(a); rr(c, -500, -24, 1000, 36, 14); fill_stroke(c, rgb('C8463E'), 13)
        bison40(c, -300, -22 - (1 - k) * 260, 430, t, 1, .92, guide=True, talk=tk(half, t), look=(.6, .1), shadow=False); n = 0
        for row, m in ((0, 4), (1, 3)):
            for j in range(m): sit40(c, 350 + (j - (m - 1) / 2) * 88, -22 - row * 136, 150, n, t, hop * (1 + .3 * row), 'shock' if hop > 8 else 'calm'); n += 1
        c.restore()
    pill(c, '1/2 TON', 300, 480, 88, out_back(ramp(u, on(half, 2) - .05, on(half, 2) + .15), 1.7), INK, SUN); vignette(c, .32)
def s_race(c, t, u, d):
    """Once. Twice. And again."""
    q = [on(half, 7) - .16, on(half, 8) - .06, on(half, 9) + .02]; v = 760
    with cam(c, 1.0, 540, 900):
        c.save(); c.translate(-(u * v) % 300 - 150, 0); meadow40(c, t, 'night', twinkle=False); c.restore(); c.rectangle(-60, 1190, W + 120, 900); fillc(c, '14243E'); [line(c, [((x - u * v * 1.25) % 1300 - 100, 1196 + 40 * (x % 7)), ((x - u * v * 1.25) % 1300 - 10, 1196 + 40 * (x % 7))], 6, rgb('4A6A86'), .7) for x in range(0, 1300, 74)]
        ph = u * 15; hero(c, 560, 1130, 330, lean=.30, feet=((.20 * math.sin(ph), -.10 * max(0, math.cos(ph))), (-.20 * math.sin(ph), -.10 * max(0, -math.cos(ph)))), hands=((.18 * math.cos(ph) , .08), (-.18 * math.cos(ph), .08)), mood='cross', look=(1, 0), pack=False)
        for i, a in enumerate(q):
            w = u - a
            if 0 < w < .62: x = lerp(-620, 1500, w / .62); bison40(c, x, 1330 - 26 * abs(math.sin(w * 14)), 470, t, 1, .92, guide=True, ph=w * 17, stride=.30, look=(.4, 0), nod=-.15); [puff(c, x - 420 - 60 * j, 1310 - 14 * j, 30 - 4 * j, rgb('8FA0B8'), .35) for j in range(4)]
    i = sum(u > a + .10 for a in q); (pill(c, 'x' + str(i), 830, 520, 130, out_back(ramp(u, q[i - 1] + .10, q[i - 1] + .26), 1.8), INK, SUN) if i else None); vignette(c, .32)
def s_told(c, t, u, d):
    """Hello!"""
    k = ease(ramp(u, .02, .24))
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900):
        meadow40(c, t, 'night', dx=-40, pool=(540, 1130, 900, 1)); herdrow40(c, t, 900, (20, 150, 930, 1060), .46, seed=2, s=170); tent40(c, 540, 1140, 860, t, .70, 1, open_=1, inside=lambda c_, w, h: (camper40(c_, 0, -h * .40, 76, t, .9, 0, 0, (0, .1), 'happy', wave=k), led40(c_, -88, -8, 62))); [spr40(c, 'back', x, 1800, 620, .50, n) for x, n in ((130, 3), (560, 4), (980, 0))]
    soundword(c, 'HI!', 770, 640, 130, SUN, u - .14, 1.9, 10, -30, .12); vignette(c, .34)

# ---------------- how to do it right ----------------
def s_lift(c, t, u, d):
    """All of them. One of them cannot do both at once."""
    q0, q1 = on(hoof, 0) + .02, on(hoof, 3); fall = ease(ramp(u, d - .52, d - .12)); X = (178, 540, 902)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900, 0, 8 * math.sin(max(0, u - d + .12) * 60) * (u > d - .12)):
        meadow40(c, t, 'night', dx=-200); herdrow40(c, t, 960, (60, 250, 440, 640, 830, 1020), .50, seed=5, s=250)
        for i in (0, 2, 1):
            a = q0 + .13 * i; h = out_back(ramp(u, a, a + .26), 1.5); w = u > q1 + .10 + .10 * i; c.save()
            if i == 1: c.translate(540 + 90 * fall, 1210); c.rotate(.52 * fall + .05 * math.sin(u * 13) * ramp(u, q1, q1 + .5) * (1 - fall)); c.translate(-540, -1210)
            if i == 2: c.translate(902 + 30 * fall, 1210); c.rotate(.12 * fall); c.translate(-902, -1210)
            front40(c, X[i], 1210, 480, t, .82, (0, 9, 7)[i], hoof=h, wink=(1 if i == 0 else -1) if w and i != 1 else 0, blink=1.0 if w and i == 1 else blink_(u, .3 + .2 * i), lid=.12, look=(0, .5) if u < q1 else (0, 0), wide=.4 * (fall > .2) if i == 2 else 0); c.restore()
        fore40(c, t, 1560, 'night')
    vignette(c, .32)
def s_cover(c, t, u, d):
    """The whole human."""
    q = on(hoof, 8) - .10; k = out_back(ramp(u, q, q + .34), 1.1); wob = .04 * math.sin(u * 5.2)
    with cam(c, lerp(1.0, 1.04, ease(u / d)), 540, 860):
        meadow40(c, t, 'night', dx=30, dy=20, pool=(540, 930, 520, 1)); tent40(c, 560, 930, 270, t, .62, 1, open_=0, bowk=0, shade=lambda c_, w, h: shadowman40(c_, w, h, t, z=1.2)); hero(c, 440, 950, 150, mood='happy', pack=False, hands=((-.20, -.08 - .05 * math.sin(t * 14)), (.15, .19))); hoofup40(c, lerp(720, 520, k) + 8 * math.sin(u * 4), lerp(2000, 890, k), 318, .84, .16 * (1 - k) + wob)
    c.rectangle(0, 0, W, H); lgrad(c, 0, 0, W, 0, ((0, (.01, .02, .06), .82), (.20, (.01, .02, .06), .30), (.36, (.01, .02, .06), 0))); c.fill(); vignette(c, .40)
def s_good(c, t, u, d):
    """Measured."""
    q = on(hoof, 13); k = ease(ramp(u, .10, q + .30)); ok = u - on(hoof, 15)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900):
        meadow40(c, t, 'night', dx=150, pool=(880, 1120, 480, 1)); herdrow40(c, t, 900, (60, 190, 330), .46, seed=3, s=170); tent40(c, 880, 1125, 330, t, .66, 1, shade=lambda c_, w, h: shadowman40(c_, w, h, t, z=1.2)); bison40(c, 40, 1205, 520, t, 1, .84, guide=True, talk=tk(hoof, t), look=(.6, 0)); dashes40(c, (420, 1150), (420 + 280 * k, 1150), 1, 11, SUN, 30); fore40(c, t, 1560, 'night')
    pill(c, '25 YARDS', 560, 1062, 58, out_back(ramp(u, q, q + .2), 1.6), INK, SUN); (tick_(c, 660, 600, 130, ok) if ok > 0 else None); vignette(c, .32)
def s_thumb(c, t, u, d):
    """They have one of these, too."""
    q = on(hoof, 21) - .06; k = ease(ramp(u, q - .30, q + .05))
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 850): meadow40(c, t, 'night', dx=-60); rulesign40(c, 540, 830, 720, k, u - q - .05, t, .94); fore40(c, t, 1600, 'night')
    vignette(c, .30)
# ---------------- the arm and the tail ----------------
def s_arm(c, t, u, d):
    """He only wants one bar."""
    q = on(arm, 2) - .10; k = out_back(ramp(u, q, q + .30), 1.2); l_ = ramp(u, on(arm, 7) - .05, on(arm, 8)); back = ease(ramp(u, on(arm, 8), on(arm, 8) + .22))
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 560, 880):
        meadow40(c, t, 'night', dx=-20, pool=(420, 1040, 620, 1)); herdrow40(c, t, 880, (640, 770, 900, 1030), .46, seed=2, s=150); tent40(c, 370, 1040, 430, t, .66, 1, open_=1)
        x, y, s_ = 690, 1090, 380; hx, hy = lerp(.16, .13, k), lerp(.16, -.52, k); r = heropack(c, x, y, s_, t, hands=((-.17, .17), (hx, hy)), mood='calm', look=(.5, -1.0 * k), lit=.9, blink=blink_(u, 1.2)); sh = r['shoulder']; px, py = sh[0] + hx * s_, sh[1] + hy * s_ - 26; screen40(c, px, py, 74, t, .06 * math.sin(t * 3), 1, l_)
        for i, h in enumerate((16, 28, 40, 52)): rr(c, px + 56 + 20 * i, py + 10 - h, 13, h, 3); c.set_source_rgba(*PAPER, .28 if not (i == 0 and (t * 1.4) % 1 < .5) else 1); c.fill()
        [spr40(c, 'back', X - (0 if i else 14) * back, 1790 + 26 * back, 600, .54, n) for i, (X, n) in enumerate(((120, 0), (560, 5), (985, 9)))]
    soundword(c, 'OOOH', 300, 1130, 96, rgb('F2C08A'), u - on(arm, 8) - .04, 1.0, 0, -40, -.06); vignette(c, .36)
def s_closer(c, t, u, d):
    """Cheese."""
    k = ease(ramp(u, .0, d)); b = abs(math.sin(u * 7.5)); r = lerp(120, 206, k)
    with cam(c, 1.0, 540, 900):
        meadow40(c, t, 'night', dx=-20, dy=30, pool=(420, 1060, 620, 1)); tent40(c, 250, 1030, 360, t, .62, 1, open_=1); y = lerp(900, 880, k) - 10 * b; x = lerp(600, 540, k); bust(c, x, y, r, t, hands=((-1.1, 3.4), (1.02, .55)), bends=(1, 1), mood='happy', look=(0, 0), tilt=.05 * math.sin(u * 7.5)); screen40(c, x + r * 1.02, y + r * .12, r * .92, t, .05, 1, 1.0 if u < d - .12 else 1.4)
    glow(c, 540, 900, 1000, (.85, .92, 1), .10 + .5 * max(0, 1 - abs(u - d + .10) / .09)); vignette(c, .34)
def dotq40(c, x, y, r, k, t):
    """A firefly that knows what is missing."""
    if k <= 0: return
    X = lerp(x + 420, x, out_cubic(k)) + 26 * math.sin(k * 9) * (1 - k); Y = lerp(y - 330, y, ease(k)); f = .85 + .15 * math.sin(t * 9); glow(c, X, Y, r * 6, rgb('E8FF7A'), .55 * f); glow(c, X, Y, r * 2.4, rgb('F6FFB8'), .9 * f); oval(c, X, Y, r, r); fillc(c, 'FCFFD8')
def s_tail(c, t, u, d):
    """Like this."""
    q = on(arm, 20) - .06; k = out_back(ramp(u, q, q + .34), 1.8); f = ramp(u, on(arm, 23) - .30, on(arm, 24) + .22)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 860):
        meadow40(c, t, 'night', dx=120, dy=150); herdrow40(c, t, 1080, (40, 230, 850, 1040), .48, seed=6, s=280, view='back'); back40(c, 540, 1600, 900, t, .86, guide=True, tail=k, sway=.4); dotq40(c, 540, 1600 - .565 * 900, 25, f, t); fore40(c, t, 1700, 'night')
    vignette(c, .32)
def s_tails(c, t, u, d):
    """Forty-three question marks."""
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900):
        meadow40(c, t, 'night', dx=-20, pool=(540, 900, 520, 1)); tent40(c, 540, 905, 250, t, .60, 1, shade=lambda c_, w, h: shadowman40(c_, w, h, t, z=1.2)); n = 0
        for y, s_, X in ((1080, 250, (70, 260, 450, 640, 830, 1020)), (1290, 330, (150, 410, 670, 930)), (1650, 500, (110, 540, 970))):
            for x in X: a = .02 + .045 * ((n * 5) % 13); k = out_back(ramp(u, a, a + .20), 2.0); back40(c, x, y, s_, t, .60 + .06 * (s_ > 300) + .08 * (s_ > 400), (n * 3 + 1) % 10, tail=max(0, k), sway=.5); n += 1
        fore40(c, t, 1740, 'night')
    vignette(c, .32)
def s_ans(c, t, u, d):
    """All together now."""
    q = on(arm, 30) - .16; w = max(0, u - q); sh = math.sin(w * 11.5) * math.exp(-w * 1.5) * (u > q)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 860):
        meadow40(c, t, 'night', dx=160, dy=-60)
        for i, (x, y, r, n) in enumerate(((170, 640, 100, 7), (540, 560, 100, 3), (910, 650, 100, 1), (120, 930, 138, 0), (960, 940, 138, 5))): bface40(c, x + sh * 30, y, r, t + i, lit=.70 + .08 * (r > 110), kind=n, lid=.45, look=(0, .15), tilt=sh * .05)
        bface40(c, 540 + sh * 44, 920, 186, t, guide=True, lit=.92, lid=.50, talk=tk(arm, t), look=(0, .1), tilt=sh * .05, badge=False)
    k = out_back(ramp(u, q + .10, q + .28), 1.8); (c.save(), c.translate(850, 480), c.rotate(.10), c.scale(max(.02, k), max(.02, k)), text(c, 'NO', 0, 50, 170, EMBER, stroke=20), c.restore()) if k > .02 else None; vignette(c, .34)


# ---------------- 3:12 AM ----------------
def s_count(c, t, u, d):
    """She counts them every hour."""
    q = [on(count, 0), on(count, 1), on(count, 2)]; P = [(-560, 0), (q[0] - .02, -140), (q[0] + .42, -140), (q[1] - .02, 190), (q[1] + .55, 190), (q[2] - .10, 520), (99, 520)]
    x = next(lerp(a[1], b[1], ease(ramp(u, a[0], b[0]))) for a, b in zip([(-.6, -420)] + P[1:], P[1:]) if u <= b[0]); mv = any(a[0] < u < b[0] and a[1] != b[1] for a, b in zip([(-.6, -420)] + P[1:], P[1:])); nod = .15 + .55 * ease(ramp(u, q[2] + .1, q[2] + .45))
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 600, 900):
        meadow40(c, t, 'late', dx=-120, pool=(930, 905, 260, .8)); tent40(c, 930, 905, 150, t, .50, .8); [hprint40(c, lerp(890, 936, v) + (8 if n % 2 else -8), lerp(1060, 926, v), lerp(17, 8, v), .25, 1, .7) for n, v in enumerate((0, .2, .38, .54, .68, .8, .9))]
        herdrow40(c, t, 930, (40, 170, 300, 440, 560), .40, seed=3, s=170, view='back'); bison40(c, x, 1105, 460, t, 1, .72, guide=True, ph=(u * 9 if mv else None), talk=tk(count, t), look=(.5, .7), nod=nod, lid=.45 if u < q[2] else .1); sleeper40(c, 150, 1185, 330, t, .62, 2); sleeper40(c, 500, 1200, 330, t, .62, 3); bed40(c, 880, 1192, 330, .6)
        pass
        fore40(c, t, 1640, 'late')
    number40(c, '41', 275, 560, u - q[0], SUN); number40(c, '42', 600, 560, u - q[1], SUN); number40(c, '?', 900, 560, u - q[2] - .12, EMBER, 170); vignette(c, .42)
def s_calf(c, t, u, d):
    """There she is. It smells of marshmallow."""
    n = .5 + .5 * math.sin(u * 13); up = ease(ramp(u, .55, .9))
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 560, 960):
        meadow40(c, t, 'late', dx=-60, dy=30, pool=(740, 1190, 860, 1)); tent40(c, 800, 1190, 980, t, .80, 1, shade=lambda c_, w, h: shadowman40(c_, w, h, t, x=.10, y=.10 - .05 * up, z=1.1, tilt=-.10 * up, face=-1, arms=((-1.5, 3.2), (1.6, 3.2)))); calf40(c, 250, 1245, 420, t, 1, .92, look=(.7, .3), nod=.12 + .05 * n, stretch=.7 + .3 * n, ears=.4, tail=.4 + .3 * math.sin(t * 9)); warm40(c, 560, 1100, 420, .28); fore40(c, t, 1600, 'late')
    soundword(c, 'SNIFF', 400, 790, 80, PAPER, u - .10, .62, -20, -40, -.08); soundword(c, 'SNIFF', 470, 700, 80, PAPER, u - .66, .62, 20, -40, .06); vignette(c, .40)
def zipshot40(c, t, zk, arm_=0.0, light=1.0, bowk=0.0, phone_=True, calfk=None, extra=None):
    """Close to the zipper: the cloth on the right, the night on the left."""
    meadow40(c, t, 'late', dx=-60, dy=90); S = 1900; X0, Y0 = 1010, 1560
    def reach(c_, w, h):
        if arm_ > .02: k = arm_; gx, gy = -w * .165, -h * .30; P = [(gx + 60, gy + 40), (lerp(gx, gx - 150, k), lerp(gy, gy - 40, k)), (lerp(gx, gx - 210, k), lerp(gy, gy - 250, k))]; c_.save(); c_.rectangle(-w, -h * 2, w + gx + 14, h * 3); c_.clip(); line(c_, P, 124, INK); line(c_, P, 88, TEAL); dd = math.atan2(P[2][1] - P[1][1], P[2][0] - P[1][0]); c_.save(); c_.translate(*P[2]); c_.rotate(dd); rr(c_, -60, -60, 40, 120, 16); fill_stroke(c_, PAPER, 14); oval(c_, 34, 0, 66, 58); fill_stroke(c_, EMBER, 16); c_.restore(); (screen40(c_, P[2][0] - 20, P[2][1] - 108, 176, t, -.10, 1, light), c_.save(), c_.translate(P[2][0] + 14, P[2][1] - 30), c_.rotate(-.35), rr(c_, -26, -46, 52, 92, 26), fill_stroke(c_, EMBER, 13), c_.restore()) if phone_ else None; c_.restore()
    tent40(c, X0, Y0, S, t, .80, 1, zipk=zk, bowk=0, peg=False, shade=lambda c_, w, h: shadowman40(c_, w, h, t, x=-.02, y=.12, z=.85, face=-1), reach=reach); (extra(c, X0, Y0, S) if extra else None)
def s_zip(c, t, u, d):
    """An arm, with a little light on the end."""
    z = ease(ramp(u, .08, .55)); a = out_back(ramp(u, .50, .84), 1.2); lk = u > .62
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 500, 900):
        zipshot40(c, t, .62 * z, a, ramp(u, .72, .80), extra=None); cface40(c, 250, 1130, 178, t, look=(.55, -.9) if lk else (.8, .1), lit=.94, ears=.9 if lk else .3, tilt=-.10 if lk else .05, wide=.35 if lk else 0, lid=0, spark=1.4, smile=1); (glow(c, 330, 940, 420, (.86, .93, 1), .30 * ramp(u, .72, .8)) if lk else None)
    vignette(c, .38)
def s_stare(c, t, u, d):
    """The answer is no."""
    k = out_back(ramp(u, .16, .50), 1.7)
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 860):
        meadow40(c, t, 'late', dx=200, dy=120); herdrow40(c, t, 1240, (60, 250, 830, 1020), .42, seed=2, s=330); c.save(); c.translate(570 + .69 * 700, 640 + .69 * 700); c.scale(700, 700); tail40(c, k, t, .74, mt(HIND, .74), .017, mink(.74), big=1.15); c.restore(); bface40(c, 540, 1000, 176, t, guide=True, lit=.86, lid=lerp(.36, .16, k), brow=-.6 * k, look=(.12, .10), wide=.12 * k, badge=False)
        [(glow(c, 540 + q_ * .47 * 176 + 22, 1010, 56, (.88, .95, 1), .8), oval(c, 540 + q_ * .47 * 176 + 22, 1006, 8, 11), fillc(c, (1, 1, 1))) for q_ in (-1, 1)]
    vignette(c, .44)
def light40(c, x, y, s, t, face=1, walk=1.0, bend=0.0, reach=None, lift=1.0, a=1.0, flood=1.0):
    """The one with the light, barefoot. flood: how much of the picture is full of it."""
    glow(c, x, y - s * .5, s * 1.9, SUN, .26 * a * flood); r = carrier(c, x, y, s, t, walk, face, a, lift, bend, reach, light=1.0 if flood > .9 else 0.0); st = s * .14 * math.cos(t * 4.4 * walk)
    if flood <= .9: glow(c, *r, s * 1.1, SUN, .55 * flood); glow(c, *r, s * .42, SUN_L, .95); oval(c, *r, s * .115, s * .115); fillc(c, 'FFF9E0')
    P = [(x + face * st, y), (x - face * st, y)] if walk else [(x - s * .07, y), (x + s * .08, y)]
    [(oval(c, X + face * s * .022, Y - s * .010, s * .050, s * .020), fillc(c, rgb('FFF3C9'), .85 * a), oval(c, X + face * s * .022, Y - s * .011, s * .042, s * .013), fillc(c, (.05, .05, .12), a)) for X, Y in P]; return r
def s_part(c, t, u, d):
    """They know him."""
    q = on(pass_, 1) - .05; k = ease(ramp(u, q, q + .65)); g = ease(ramp(u, 0, .9)); y = lerp(925, 1035, ramp(u, 0, d)); s_ = lerp(150, 262, ramp(u, 0, d))
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 920):
        meadow40(c, t, 'late', dx=-90, dy=10); warm40(c, 540, y - 60, 640, .42 * g)
        for (y_, sz, X, sd) in ((905, 165, (30, 150, 270, 390, 510, 630, 750, 870, 990), 1), (1010, 240, (60, 230, 400, 560, 720, 890, 1050), 2)):
            herdrow40(c, t, y_, [x + (-1 if x < 540 else 1) * k * lerp(150, 60, abs(x - 540) / 540) for x in X], .50, seed=sd, s=sz); (light40(c, 540 + 10 * math.sin(t * 2), y, s_, t, 1, 1.0) if sd == 1 else None)
        for x, n, si in ((110, 4, -1), (330, 6, -1), (770, 8, 1), (985, 2, 1)): X_ = x + si * k * 120; front40(c, X_, 1260, 400, t, .66, n, look=(-si * .9, -.35), lid=.25, blink=blink_(u, .5 + .1 * n), tilt=.06 * si * k)
        [warm40(c, 540 + si * (120 + 60 * k), 1010, 260, .20 * g) for si in (-1, 1)]; fore40(c, t, 1560, 'late')
    vignette(c, .42)
def s_past(c, t, u, d):
    """Not one tail goes up."""
    x = lerp(-260, 1330, u / d); 
    with cam(c, lerp(1.0, 1.04, ease(u / d)), 540, 900):
        meadow40(c, t, 'late', dx=60, dy=60); warm40(c, x + 60, 700, 760, .40)
        for i, (X, Y, r, n) in enumerate(((165, 860, 142, 1), (540, 830, 150, 8), (915, 860, 142, 3))): v = clamp(1 - abs(x - X) / 420); bow_ = ease(ramp(x, X - 160, X + 60)) * (1 - ease(ramp(x, X + 200, X + 460))); bface40(c, X, Y + 46 * bow_, r, t + i, kind=n, lit=.50 + .46 * v, look=(clamp((x - X) / 260, -1, 1), .05 + .5 * bow_), lid=.22 + .35 * bow_, tilt=.05 * clamp((x - X) / 400, -1, 1), smile=1)
        light40(c, x, 1530, 940, t, 1, 1.0, flood=.5); fore40(c, t, 1610, 'late')
    vignette(c, .40)
def lamp40(c, x, y, r, t):
    glow(c, x, y, r * 9, SUN, .55); glow(c, x, y, r * 4, SUN_L, .85); glow(c, x, y, r * 2.1, (1, .98, .88), 1); [line(c, [(x + r * 1.5 * math.cos(a), y + r * 1.5 * math.sin(a)), (x + r * (2.1 + .25 * (i % 2)) * math.cos(a), y + r * (2.1 + .25 * (i % 2)) * math.sin(a))], r * .12, rgb('FFF6D8'), .75) for i, a in enumerate([.2 + i * 6.283 / 12 + .03 * math.sin(t * 2) for i in range(12)])]; oval(c, x, y, r, r); fillc(c, 'FFFBEA')
def s_tie(c, t, u, d):
    """He knows that one will want to come out again."""
    a = 1 - ease(ramp(u, .16, .46)); z = 1 - ease(ramp(u, .42, .72)); bk = ramp(u, .98, 1.24); f = ease(ramp(u, .10, .40)); py = lerp(870, 1445, f * f)
    def hands(c_, X0, Y0, S):
        w, h = S, S * .64; zx, zy = X0 - w * .185 + 4, Y0 - h * .03; ZX, ZY = (X0 + v for v in (0, 0)); P = zipline40(w, h, z * .31, z * .31 + .01)[0]; px, pz = X0 + P[0], Y0 + P[1]
        warm40(c_, 330, 760, 800, .50); j = 16 * math.sin(u * 15) * (u > .8) * (u < 1.24)
        if bk > .01: bow(c_, px + 2, pz + 26, 200 * max(.05, out_back(bk, 1.7)), t, .3, 1)
        o = ease(ramp(u, 1.30, 1.55)); [darkarm39(c_, A, E, (H_[0] - o * 220, H_[1] + 60 * o), m, 62, tn) for A, E, H_, m, tn in (((-140, 1420), (240, 1330), (px - 96 + j, pz + 74), 1, -.15), ((-120, 1130), (300, 1080), (px - 70 - j, pz - 66), -1, .25))]
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 560, 1100): zipshot40(c, t, .62 * z, a, 1 - ramp(u, .1, .2), phone_=u < .12, extra=hands); (screen40(c, lerp(480, 400, f), py, 130, t, -1.2 * f, 1, .7) if .12 <= u else None); lamp40(c, 118, 560, 78, t)
    vignette(c, .40)
def far40(c, t, x, y, s, face=1, walk=1.0, lift=1.0, bend=0.0): return light40(c, x, y, s, t, face, walk, bend, None, lift)
def s_why(c, t, u, d):
    """It has a question. It also has something in its mouth."""
    q = on(why, 2); lk = u > .62
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900):
        meadow40(c, t, 'late', dx=-200, dy=40); far40(c, t, lerp(860, 940, u / d), 905, 170); warm40(c, 860, 830, 420, .30); spr40(c, 'back', 930, 1700, 640, .50, 3); bface40(c, 710, 810, 176, t, guide=True, lit=.80, look=(.8, -.1), lid=.35, badge=False); cface40(c, 290, 1010, 156, t, lit=.94, look=(.75, -.75), talk=0, ears=.7, tilt=-.12, wide=.2, lid=0, hold=lambda c_: grin40(c_, 0, 1.0 + .06 * tk(why, t), .54, t, .8, .06 + .05 * math.sin(t * 9))); fore40(c, t, 1640, 'late')
    vignette(c, .40)
def s_ask(c, t, u, d):
    """That is all there is to it."""
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 830):
        meadow40(c, t, 'late', dx=200, dy=60); spr40(c, 'front', 90, 1500, 640, .42, 0); spr40(c, 'front', 1010, 1500, 640, .42, 7); bface40(c, 540, 850, 214, t, guide=True, lit=.92, talk=tk(ask, t), look=(.55, -.12), lid=.34, blink=blink_(u, .16), smile=1.0, tilt=.03); warm40(c, 900, 700, 620, .30); [(glow(c, 540 + q_ * .47 * 214 + 36, 850 + 4, 54, SUN_L, .9), oval(c, 540 + q_ * .47 * 214 + 36, 850, 9, 9), fillc(c, 'FFFBE6')) for q_ in (-1, 1)]
    vignette(c, .42)
def s_bows(c, t, u, d):
    """He asks again, on the way out."""
    b = math.sin(math.pi * clamp((u - .22) / .80)) ** .8 if .22 < u < 1.02 else 0; w = 0 if .12 < u < 1.08 else 1; x = 800 + 40 * ramp(u, 0, .12) + 90 * ramp(u, 1.08, 1.5)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 640, 880):
        meadow40(c, t, 'late', dx=-140, dy=30); light40(c, x, 960, 250, t, -1 if w == 0 else 1, w, .55 * b); [spr40(c, 'back', X, Y + 34 * b, S, .50, n) for X, Y, S, n in ((90, 1130, 300, 4), (330, 1150, 320, 8), (980, 1140, 310, 1))]; back40(c, 500, 1520 + 40 * b, 620, t, .74, guide=True, tail=0); calf40(c, 930, 1600 + 20 * b, 300, t, -1, .84, look=(.2, -.9), nod=-.35 + .5 * b, tail=.2, hold=lambda c_: grin40(c_, .03, .06, .16, t, .7, .2)); fore40(c, t, 1690, 'late')
    vignette(c, .42)


# ---------------- morning ----------------
def s_sun(c, t, u, d):
    """The bison go first."""
    k = ease(ramp(u, 0, .42)); go = u * 74
    with cam(c, lerp(1.05, 1.0, ease(u / d)), 540, 900):
        meadow40(c, t, 'late', dx=-60, tod2='dawn', k=k, sun=(215, lerp(800, 700, ease(u / d)), k)); tent40(c, 215, 1180, 400, t, .98, .1, bowk=1); L_ = lerp(.6, 1, k)
        walkers40(c, t, 965, [x + go * .7 for x in (420, 560, 700, 830, 960)], 150, L_, 5); walkers40(c, t, 1065, [x + go for x in (520, 740, 940)], 225, L_, 5.5); bison40(c, 1010 + go * .3, 1190, 330, t, 1, L_, guide=True, ph=t * 6, talk=tk(sun, t), look=(-.6, 0)); calf40(c, 560 + go * 1.2, 1200, 170, t, 1, L_, ph=t * 11, look=(.4, 0), hop=.25 * abs(math.sin(t * 7)), tail=.5, hold=lambda c_: grin40(c_, .03, .06, .15, t, .1)); fore40(c, t, 1600, 'dawn' if k > .5 else 'late', a=1)
    glow(c, 215, 720, 900, SUN_L, .22 * k); vignette(c, .22, (.12, .06, .12))
def s_waits(c, t, u, d):
    """He is good at this part."""
    lk = (.9, -.45) if u < .85 or u > 1.5 else (.2, .9); w = ease(ramp(u, .60, .90)) * (1 - ease(ramp(u, 1.45, 1.65))); SUNNY[0] = .75
    def out(c_): c_.save(); c_.translate(350, 150); c_.scale(.62, .62); meadow40(c_, t, 'dawn', dx=-40); walkers40(c_, t, 1000, [420 + 210 * i + 70 * u for i in range(5)], 170, 1, 5); calf40(c_, 330 + 90 * u, 1010, 110, t, 1, 1, ph=t * 11, hop=.2 * abs(math.sin(t * 7)), tail=.6); c_.restore()
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900):
        tentwall40(c, t); meshwin40(c, 520, 440, 500, 420, out); bust(c, 330, 930, 172, t, hands=((-.8, 2.2), (lerp(.85, .95, w), lerp(2.2, 1.35, w))), bends=(1, -1), mood='calm', look=lk, blink=blink_(u, .30, 1.2)); wrist40(c, 330 + 172 * lerp(.85, .95, w) - 40, 930 + 172 * lerp(2.2, 1.35, w) + 44, 54, '5:38', -.55) if w > .02 or True else None
    vignette(c, .30, (.2, .06, .05)); SUNNY[0] = 0.0
def s_likes(c, t, u, d):
    """That is not what it means."""
    h = abs(math.sin(u * 8.2)); SUNNY[0] = 1.0; k = out_back(ramp(u, .02, .24), 1.4)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 900):
        meadow40(c, t, 'dawn', dx=30, sun=(150, 640, 1)); tent40(c, 235, 1010, 330, t, .98, .05, open_=1); r_ = hero(c, 470, 1060, 340, mood='calm', look=(.7, .1), blink=0, hands=((-.17, .17), (lerp(.16, .30, k), lerp(.17, .02, k)))); X, Y = r_['shoulder'][0] + 340 * lerp(.16, .30, k), r_['shoulder'][1] + 340 * lerp(.17, .02, k); (line(c, [(X, Y - 8), (X, Y - 44)], 34, INK), line(c, [(X, Y - 8), (X, Y - 44)], 19, EMBER), oval(c, X, Y + 2, 17, 15), fillc(c, EMBER)) if k > .5 else None
        calf40(c, 700, 1500, 400, t, 1, 1, look=(-.8, -.5), hop=.55 * h, tail=.7 + .3 * math.sin(t * 14), ears=.8, talk=tk(likes, t), wide=.2); fore40(c, t, 1640, 'dawn')
    vignette(c, .20, (.12, .06, .12)); SUNNY[0] = 0.0
def s_meas(c, t, u, d):
    """One eye shut. It covers all of her."""
    k = ease(ramp(u, .12, .60)); h = abs(math.sin(u * 8.2)) * .4 * (1 - k)
    with cam(c, lerp(1.0, 1.04, ease(u / d)), 540, 860):
        meadow40(c, t, 'dawn', dx=-30, dy=20, sun=(900, 610, 1)); walkers40(c, t, 905, [150 + 120 * i for i in range(3)] + [860, 990], 92, 1, 0); calf40(c, 548, 918, 84, t, -1, 1, hop=h, tail=1, ears=.6); bison40(c, 700, 925, 120, t, -1, 1, guide=True, look=(.4, 0)); fore40(c, t, 1700, 'dawn'); thumbup40(c, lerp(250, 552, k), lerp(1150, 872, k) + 5 * math.sin(u * 4), 158, 1.0, rot=lerp(-.25, 0, k))
    c.rectangle(0, 0, W, H); lgrad(c, 0, 0, W, 0, ((0, (.10, .05, .10), .72), (.16, (.10, .05, .10), .22), (.30, (.10, .05, .10), 0))); c.fill(); vignette(c, .24, (.12, .06, .12))
def s_goodh(c, t, u, d):
    """High praise."""
    q = on(meas, 3); nd = .5 - .5 * math.cos(clamp((u - q) / .5) * 2 * math.pi)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 830):
        meadow40(c, t, 'dawn', dx=180, dy=-60, sun=(860, 520, 1)); spr40(c, 'front', 70, 1540, 680, .96, 0); spr40(c, 'front', 1020, 1530, 680, .96, 5); bface40(c, 540, 840 + 34 * nd, 212, t, guide=True, lit=1.0, talk=tk(meas, t), look=(-.2, .1), lid=.40, smile=1.6, blink=1.0 if u > q + .55 else 0)
    vignette(c, .20, (.12, .06, .12))
def s_tour(c, t, u, d):
    """Everybody looks at somebody."""
    q = on(tour, 8) - .05; w = u > q + .12; lk = lambda x: ((clamp((420 - x) / 260, -1, 1), .75) if w else (0, 0)); fl = u - q - .55
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 520, 900):
        meadow40(c, t, 'day', dx=90); toursign40(c, 800, 548, 480, 1, .02); front40(c, 160, 1180, 440, t, 1, 0, look=lk(160), lid=.2 if w else .4, blink=blink_(u, .8)); front40(c, 960, 1240, 440, t, 1, 7, look=lk(960), lid=.2 if w else .4, blink=blink_(u, 1.1)); front40(c, 610, 1220, 520, t, 1, guide=True, look=lk(610), lid=.42 if not w else .25, talk=tk(tour, t), blink=blink_(u, 1.5), tilt=-.04 * w, badge=False)
        cfront40(c, 385, 1712, 340, t, 1, look=(0, 0) if not w else ((.8 if u < q + .55 else -.8), -.5), ears=.2 if not w else .9, lid=0, wide=.35 * w, blink=0, chew=0 if w else t * 9, hold=lambda c_: grin40(c_, 0, 1.02, .56, t, 1.0 if fl > 0 else .0)); fore40(c, t, 1790, 'day')
    if fl > 0: glow(c, 390, 1500, 900, (1, 1, 1), max(0, 1 - fl / .14)); 
    vignette(c, .16, (.05, .12, .10))
def s_pics(c, t, u, d):
    """Forty-three new pictures."""
    Q = [0, .46, .92, 1.40]; i = sum(u >= a for a in Q) - 1; v = u - Q[i]; sl = ease(ramp(v, 0, .16)) if i else 1.0; n = ('1', '17', '42', '43')[i]; SUNNY[0] = 1.0
    with cam(c, lerp(1.0, 1.04, ease(u / d)), 540, 880):
        meadow40(c, t, 'day', dx=-120, dy=-186); wash(c, (.10, .22, .16), .30); phonepic40(c, 540, 905, .84, snap40(i, t), .012 * math.sin(t * 2), n, sl if sl < 1 else 0, snap40(i - 1, t) if i and sl < 1 else None)
        for k_ in (-1, 1): line(c, [(540 + k_ * 540, 2020), (540 + k_ * 300, 1390)], 168, INK); line(c, [(540 + k_ * 540, 2020), (540 + k_ * 300, 1390)], 128, TEAL); c.save(); c.translate(540 + k_ * 286, 1326); c.rotate(-k_ * .35); rr(c, -86, 34, 172, 58, 24); fill_stroke(c, PAPER, 15); oval(c, 0, -26, 86, 80); fill_stroke(c, EMBER, 17); c.restore(); oval(c, 540 + k_ * 232, 1258, 39, 62, k_ * .5); fill_stroke(c, EMBER, 15)
        for j, (dx, L_) in enumerate(((-130, 80), (40, 120), (160, 60))): y0 = 1372; ll = L_ + 40 * ((t * .5 + j * .3) % 1); line(c, [(540 + dx, y0), (540 + dx, y0 + ll)], 13, rgb('CFEFFF'), .85); oval(c, 540 + dx, y0 + ll, 11, 15); fillc(c, 'E8F8FF', .9)
    vignette(c, .22, (.05, .12, .10)); SUNNY[0] = 0.0
def queue40(c, t, x0=0.0, y=1190):
    """Everybody he has met."""
    moose_front(c, x0 + 760, y, 520, t, lit=1.0, watch=True, look=(-.8, .1), lids=.35); wolf_sit(c, x0 + 1060, y + 20, 330, t, face=-1, look=.2); beaver28(c, x0 + 1270, y + 30, 74, t, 1.0, look=(-.8, 0)); pel34(c, x0 + 1470, y + 20, 360, -1, t, 1.0, look=(.4, 0)); bear_stand(c, x0 + 1760, y, 560, t, .5, lit=1.0, head_=lambda c_, X, Y, R_: bear_head(c_, X, Y, R_, look=(-.7, 0), lit=1.0) if False else None) if False else None; goat30(c, x0 + 1680, y - 330, 76, t, look=(-.8, 0), body=True); crow27(c, x0 + 640, y - 610, 40, t, 1.0, -1)
def s_queue(c, t, u, d):
    """Next group, please."""
    p = lerp(0, -560, ease(ramp(u, .35, d - .05)))
    with cam(c, 1.0, 540, 900):
        c.save(); c.translate(p * .35, 0); meadow40(c, t, 'day', dx=140); c.restore(); c.save(); c.translate(p, 0); queue40(c, t, 40); front40(c, 215, 1240, 520, t, 1, guide=True, talk=tk(next_, t), look=(.8, 0), lid=.45, badge=True, hoof=.0); rope40(c, [470, 760, 1050, 1340, 1630, 1920], 1290, 130); [pdog35(c, 40 + x, 1330, 130, t, look=(-.8, 0), hole=False) for x in (520, 1230, 1560)]; c.restore(); fore40(c, t, 1640, 'day')
    vignette(c, .16, (.05, .12, .10))
def s_him(c, t, u, d):
    """Oh no."""
    e = u - (d - 1.0); w = u > .34; SUNNY[0] = 1.0
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 860):
        meadow40(c, t, 'day', dx=-160); goat30(c, 640, 815, 46, t, look=(-.8, 0)); moose_front(c, 800, 1090, 430, t, lit=1.0, watch=True, look=(-.7, .1), lids=.30); crow27(c, 700, 588, 32, t, 1.0, -1); wolf_sit(c, 1000, 1140, 260, t, face=-1, look=.2); beaver28(c, 905, 1230, 56, t, 1.0, look=(-.8, 0)); r = 190; x, y = 330, 940; bust(c, x, y, r, t, hands=((-.85, 2.7), (.70, 1.55)), mood='shock' if w else 'calm', look=(.9, -.25) if w else (.55, .8), blink=blink_(u, .24, d - .35)); screen40(c, x + r * .80, y + r * 1.30, r * .86, t, .10, 1, 0); fore40(c, t, 1700, 'day')
        [flash40(c, X, Y, u - a, 210) for X, Y, a in ((800, 720, .60), (960, 960, .78), (640, 800, .98), (905, 1080, 1.14))]
    vignette(c, .20, (.05, .12, .10)); SUNNY[0] = 0.0

SHOTS = [(0, s_look), (hook.at(3) - .08, s_ring), (hook.at(5) - .10, s_wild), (pet.t0 - .08, s_pet), (no.t0 - .10, s_no), (title.t0 - .32, s_title), (calm.t0 - .10, s_board), (calm.at(9) - .10, s_walks), (fast.t0 - .10, s_fast), (half.t0 - .10, s_half), (half.at(5) - .06, s_race), (half.at(10) - .12, s_told),
         (hoof.t0 - .10, s_lift), (hoof.at(6) - .08, s_cover), (hoof.at(12) - .12, s_good), (hoof.at(18) - .10, s_thumb), (arm.t0 - .10, s_arm), (arm.at(12) - .08, s_closer), (arm.at(17) - .10, s_tail), (arm.words[25][2] + .02, s_tails), (arm.at(28) - .02, s_ans),
         (count.t0 - .20, s_count), (count.t1 + .42, s_calf), (count.t1 + 1.72, s_zip), (count.t1 + 3.02, s_stare), (pass_.t0 - .50, s_part), (pass_.t1 + .40, s_past), (pass_.t1 + 2.05, s_tie), (why.t0 - .10, s_why), (ask.t0 - .10, s_ask), (ask.t1 + .10, s_bows),
         (sun.t0 - .20, s_sun), (sun.at(6) - .12, s_waits), (likes.t0 - .10, s_likes), (meas.t0 - .10, s_meas), (meas.at(3) - .10, s_goodh), (tour.t0 - .10, s_tour), (tour.t1 + .72, s_pics), (next_.t0 - .12, s_queue), (next_.t1 + .52, s_him)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]; [ch.__setitem__('t1', q) for ch in CH for q in STARTS if ch['words'][-1][2] - .02 < q < ch['t1']]
NOCLOCK = {'s_title'}
def draw(c, t):
    c.set_source_rgb(*rgb('0A1030')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; u = t - STARTS[i]; SUNNY[0] = 0.0
    c.save(); f(c, t, u, STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm == 's_sun' else 0)
    night_tag(c, NIGHT); draw_caption(c, CH, t, CAP_Y); (follow_button(c, t - TOTAL + 1.0) if t > TOTAL - 1.0 else None)
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep40_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
