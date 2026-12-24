"""Episode 15: the echo. A flashlight dies deep in a cave. He shouts, and the echo answers with a nicer voice. He whistles three times and it whistles back, four times. At 3 AM it says hello first.
In the morning a little light falls in: on the other side of the same column sits another lost caver, who has thought all night that HE is the echo. Both laugh. Both stop. The echo does not.
In the dark one only sees what a sound draws: yellow for him, green for whoever answers, blue for the drips, and red for the fourth whistle, which comes from the other side. The passage in the first second and in the last one is the same drawing."""
import sys
from assets_cave import *
from assets_sea import torch
from assets_ice import sun_

PLAN = [('hook', .30, .34), ('call', .10, .34), ('title', .08, .38), ('stay', .10, 1.46), ('yell', .08, .22), ('e1', .18, .46), ('just', .05, .36), ('wh', .10, 4.05), ('four', .05, .74), ('bag', .12, .38), ('three', .14, .38), ('e2', .05, .82), ('didnt', .05, .70), ('quiet', .10, .86), ('sun', .16, .78), ('she', .25, .44), ('laugh', .12, .92), ('end', .10, 1.66)]
L, TOTAL = timeline('ep15', PLAN)
CH = caption_chunks(L); SAY['echo'] = SAY['caver'] = HERS
hook, call, title, stay, yell, e1, just, wh, four, bag, three, e2, didnt, quiet, sun, she, laugh, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and ch['t0'] > hook.at(7) - .10: ch['col'] = EMBER
DEAD = hook.at(2) + .16                                   # the flashlight
B3 = [wh.t1 + .18 + .37 * i for i in range(3)]            # his three blasts
B4 = [B3[0] + 1.42 + .37 * i for i in range(3)] + [B3[0] + 1.42 + .74 + .86]      # the answer, and one more
M0, M1 = 1217, 1857      # 8:17 PM; 6:57 AM, sunrise at Mammoth Cave, Kentucky, on Dec 30
minute = clock([(0, 1217), (call.t1, 1218), (stay.t0, 1220), (stay.t1 + 1.3, 1223), (yell.t0, 1225), (e1.t1, 1226), (just.t1, 1227), (wh.t0, 1230), (four.t1 + .5, 1233), (bag.t0 - .14, 1234), (bag.t0 + .16, 1438), (bag.t1, 1441), (three.t0 - .16, 1442), (three.t0 + .10, 1620), (didnt.t1, 1621), (quiet.t1 + .8, 1624), (sun.t0 - .16, 1625), (sun.t0 + .06, 1857), (TOTAL, 1859)])
CX = 40.0      # where the camera stands all night: the right edge of the picture ends inside the column
HX, HY = HIM15 - CX, FLOOR + 6
DRIPS = [hook.at(3) - .12, hook.at(9) - .2, call.at(8) - .1, stay.at(4), stay.at(9), e1.t1 + .22, just.at(2), wh.at(1), wh.at(4), four.t0 + .1, four.t1 + .34, bag.at(2), bag.at(6), bag.at(12), three.at(1), three.at(3), e2.t1 + .42, didnt.t1 + .20]
def drips(x=300, y=1180, p=.75): return [ring(x + 260 * math.sin(i * 2.4), y + 40 * math.cos(i * 1.7), q, DRIP, p) for i, q in enumerate(DRIPS)]
def noise_(o, x, y, col, p=.8, every=2): return [ring(x, y, w[1], col, p * (1 if i % every == 0 else .6), 1250, 1.5) for i, w in enumerate(o.words) if i % every == 0]
def night_him(k, t, bagon, flat=True, **f):
    """He, at the foot of the column, before or after midnight."""
    if bagon: return bagged(k, HX, HY, 430, 'him', t, face=-1, flat=flat, **f)
    f.pop('crinkle', 0); f.pop('sh', 0); q = sit(k, HX, HY, 400, t, hug=1.0, **f); return q['head'], q['r']
def wide(c, t, rings, bagon=False, base=.10, look=(0, 0), blink=0.0, z=1.0, zx=640, zy=1000, dy=0, eyes=True, wide_=1.0, over=None, **f):
    """The view that does not change all night."""
    pos = {}
    def fn(k):
        with Cam(k, z, zx, zy, 0, dy): chamber(k, CX, True); pos['h'] = night_him(k, t, bagon, True, look=look, blink=blink, **f); (hx, hy), r = pos['h']; pos['d'] = k.user_to_device(hx, hy); over(k) if over else None
    S = lambda x, y: (zx + (x - zx) * z, zy + dy + (y - zy) * z); sonar(c, t, fn, [(S(q[0], q[1]) + q[2:5] + (q[5] * z, q[6])) for q in rings], base); (hx, hy), r = pos['h']; x, y = S(hx, hy)
    if eyes: glow_eyes(c, x, y, r * z, look, blink, 1, wide_, tilt=f.get('tilt', 0))
    return x, y, r * z
def face(c, t, rings, x=540, y=900, r=215, look=(0, 0), blink=0.0, base=.12, cx=300, extra=None, hands=None, bends=(1, -1), mood='scared', wide_=1.0, brow=0.0, lid=0.0, bagon=False, tilt=0.0, talk=0.0, sh=0.0, after=None, fill=.20, front=(True, True), eyes=True):
    """Only him."""
    jx = sh * 4 * math.sin(t * 57)
    def fn(k):
        k.save(); k.translate(-140, -700); k.scale(1.55, 1.55); chamber(k, cx, True); k.restore()
        if bagon: bagged(k, x + jx, y + r * 3.83, r * 4.878, 'him', t, face=-1, flat=True, look=look, blink=blink, mood=mood, tilt=tilt, talk=talk)
        else: bust(k, x + jx, y, r, t, hands=hands, bends=bends, front=front, mood=mood, look=look, blink=blink, halo=False, tilt=tilt, talk=talk)
        extra(k) if extra else None
    sonar(c, t, fn, rings, base, fill); glow_eyes(c, x + jx, y, r, look, blink, 1, wide_, brow, tilt, lid) if eyes else None; after(c) if after else None

# ---------------- the light goes ----------------
def beam_lit(t):
    """How much light the flashlight still gives."""
    if t > DEAD: return 0
    a = hook.at(1); return 1.0 if t < a else (.25 if int(t * 21) % 3 == 0 else .85) if t < DEAD - .10 else .35
def s_beam(c, t, u, d):
    """Just a cave."""
    k = beam_lit(t); sx, sy = 540 + 16 * math.sin(t * 2.1), 880 + 10 * math.sin(t * 2.9)
    with Cam(c, 1.10 + .05 * u / d, 540, 880): passage(c, t); gloom(c, .985 - .03 * k, [(sx, sy + 20, 620, 470, k, 0), (sx, sy + 10, 460, 340, k, 0)]); soft(c, sx, sy, 520, 400, rgb('FFF0C0'), .36 * k)
    j = 10 * math.sin(t * 60) * (t > hook.at(1)); c.save(); c.translate(j, 0); sleeve(c, (1010, 2050), (846, 1640), 230, 1); torch(c, 800, 1560, 330, -2.02, 1.0 if k > .3 else .15, 0); c.restore(); c.push_group(); c.set_source_rgba(.02, .01, .05, .62 - .30 * k); c.paint(); c.pop_group_to_source(); g = cairo.LinearGradient(0, 1250, 0, 1560); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 1); c.mask(g); vignette(c, .6)
def s_deep(c, t, u, d):
    """This deep."""
    q = DRIPS[0]; e = ramp(u, .75, .95) * (1 - ramp(u, d - .2, d - .05))
    with Cam(c, 1.0 + .06 * ease(u / d), 700, 1000): sonar(c, t, lambda k: cutaway(k, t), [ring(700, 1130, START['s_deep'] + .06, DRIP, 1.0, 1500, 2.2), ring(700, 1130, q + .5, DRIP, .7, 1500, 2.0)], .16, .10); glow_eyes(c, 716, 1092, 62, (0, 0), 1 if .5 < u < .6 else 0); k = out_back((u - .22) / .25, 1.7); (c.save(), c.translate(716, 910), c.scale(max(.02, k), max(.02, k)), text(c, 'YOU', 0, 0, 104, HIS, stroke=15), poly(c, [(-26, 24), (26, 24), (0, 62 + 6 * math.sin(t * 9))]), fill_stroke(c, HIS, 9), c.restore()) if k > .05 else None
    if e > .02: [(c.new_path(), c.arc(214 + 30 * i, 1566, 6.5, 0, 2 * math.pi), fillc(c, ITS, .95 * e)) for i in (0, 1)]
    vignette(c, .5)
def s_echo(c, t, u, d):
    """Whatever it says."""
    a = hook.at(11) - .04; lk = ease(ramp(t, a - .1, a + .15))
    face(c, t, drips(860, 1000) + [ring(1060, 820, a + .30 * i, HERS, .85 - .25 * i, 1300, 1.3) for i in range(3)], look=(1.35 * lk, -.1 * lk), y=930, r=205, mood='scared'); [soundword(c, 'ECHO', (800, 890, 965)[i], (540, 412, 318)[i], (128, 88, 58)[i], HERS, t - a - .28 * i, 1.6, 20, -20, .06 * (i - 1), .15, a=(1, .85, .7)[i]) for i in range(3)]; vignette(c, .5)
def s_phone(c, t, u, d):
    """No, the phone will not help."""
    off = call.t0 + 1.62; on = 1 if t < off else 0; red = .5 + .5 * math.sin(t * 9)
    def scr(k):
        k.set_source_rgb(*rgb('18224E')); k.paint(); text(k, '8:17', 0, -170, 210, PAPER); rr(k, -150, 40, 270, 126, 26); k.set_source_rgb(*rgb('FF5A4A')); k.set_line_width(16); k.stroke(); rr(k, 130, 78, 24, 50, 8); fillc(k, 'FF5A4A'); rr(k, -132, 58, 26, 90, 8); fillc(k, 'FF5A4A', .35 + .65 * red); text(k, '1%', 4, 132, 84, PAPER); text(k, 'LOW BATTERY', 0, 270, 70, rgb('FF8A7A'))
    with Cam(c, 1.0 + .07 * ease(u / d), 540, 900):
        if on: c.set_source_rgb(.03, .025, .07); c.paint(); soft(c, 540, 850, 900, 900, rgb('5A74E0'), .55); bust(c, 540, 600, 176, t, mood='sad', look=(0, 1.2), halo=False, hands=((-.95, 3.35), (.95, 3.35))); gloom(c, .62, [(540, 900, 640, 720, .95, 0)]); phone(c, 540, 1020, .47, .02, scr, 1.0); [(c.save(), c.translate(x, 1190), c.scale(.72, 1), c.new_path(), c.arc(0, 0, 78, 0, 2 * math.pi), c.restore(), fill_stroke(c, mix(EMBER, (.05, .04, .1), .1), 14)) for x in (384, 696)]
        else: sonar(c, t, lambda k: bust(k, 540, 600, 176, t, mood='scared', halo=False), [], .10); glow_eyes(c, 540, 600, 176, (0, .9), 0)
    vignette(c, .5)
def s_hand(c, t, u, d):
    """Up and down in front of his nose."""
    a = call.at(5) - .25; v = ramp(t, a, a + 1.55); hx = 540 + 330 * math.cos(v * math.pi * 2.0); show = t > a; y = 900
    def hand(k, solid=False): mitt15(k, hx, y + 40, 235, .10 * math.sin(t * 9), 'solid', arm=True)
    def after(c):
        if show: c.save(); c.push_group(); hand(c); g = c.pop_group(); c.set_source_rgba(.016, .014, .040, 1); c.mask(g); c.restore()
    face(c, t, drips(200, 1200, .9), x=540, y=y, r=230, look=(.9 * (hx - 540) / 330 if show else 0, .1), extra=hand if show else None, after=after, base=.10, wide_=1.05); vignette(c, .5)
def s_idea(c, t, u, d):
    """There it is!"""
    k = ease(ramp(u, .05, .55)); face(c, t, [ring(540, 1180, START['s_idea'] + .10, HIS, .35, 800, 1.6)], x=400, y=800, r=180, look=(1.1, .9), base=.10, wide_=1.05); mitt15(c, 760, 1060, 250, .10, 'dots', HIS, t, k, show=1, wave=.16 * math.sin(t * 10)); glow(c, 760, 1040, 420, HIS, .16 * k); vignette(c, .5)
def s_brain(c, t, u, d):
    """The artist."""
    a = call.at(19) - .10; pt = clamp(u / (d - .45)); an = -1.2 + 5.6 * pt; hx, hy = 330, 860; bx, by = hx + 240 * math.cos(an), hy - 20 + 260 * math.sin(an); extra_ = ease(ramp(t, call.at(20), call.at(20) + .35))
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 900):
        c.set_source_rgb(.016, .014, .040); c.paint(); soft(c, 540, 900, 760, 760, rgb('5B3FA8'), .30); glow(c, hx, hy, 430, HIS, .20); mitt15(c, hx, hy, 270, -.06, 'dots', HIS, t, 1, show=1)
        if extra_ > .02:      # one thumb too many, and a face
            c.save(); c.translate(hx, hy); c.rotate(-.06); c.scale(-270, 270); path(c, ('M', .44, .10), ('C', .60, -.06, .82, -.04, .86, .12), ('C', .90, .32, .62, .50, .44, .64)); c.set_dash([.10, .13], -t * .6); c.set_source_rgba(*HIS, extra_); c.set_line_width(.075); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore(); [(c.new_path(), c.arc(hx + d_ * 46, hy - 40, 12, 0, 2 * math.pi), fillc(c, HIS, extra_)) for d_ in (-1, 1)]; c.new_path(); c.arc(hx, hy + 6, 44, .15 * math.pi, .85 * math.pi); c.set_source_rgba(*HIS, extra_); c.set_line_width(14); c.stroke()
        X, Y, S = 800, 1000, 225; brush15(c, bx + 30, by + 4, 150, 1.05 + .15 * math.sin(t * 14)); brain15(c, X, Y, S, t, ((bx + 150 - X) / S, (by - 66 - Y) / S)); text(c, 'HANDS', 770, 700, 92, PAPER, stroke=13) if False else None
    vignette(c, .5)
def s_title(c, t, u, d):
    with Cam(c, 1.08 - .07 * ease(u / d), 540, 1200): hill15(c, t); cavesign(c, 236, 1636, 200)
    with Cam(c, .97, CX_, 480): title_words(c, u, 480)
    vignette(c, .45)
CX_ = W / 2

# ---------------- rule one ----------------
def s_feel(c, t, u, d):
    """One more step."""
    stp = [START['s_feel'] + .18 + .46 * i for i in range(5)]; n = sum(1 for q in stp if t > q); x = 150 + 86 * min(n, 4) + 86 * (ease(ramp(t, stp[min(n, 4)] - .30, stp[min(n, 4)])) if n < 5 else 0); a = stay.at(4) + .30; ph = u * 7; over_ = t > stp[4]
    def him(k): return hero(k, x, 1196, 560, feet=((-.12, 0), (.16 if n < 4 else .22, -.03 * abs(math.sin(ph)) if not over_ else -.02)), hands=((.30, .02 + .03 * math.sin(t * 8)), (.36, -.02 + .03 * math.cos(t * 9))), lean=.10, mood='scared', look=(1, 0), pack=True)
    pos = {}
    def fn(k): edge15(k, True); pos.update(him(k))
    with Cam(c, 1.0, 540, 900): sonar(c, t, fn, [ring(150 + 86 * (i + 1) + 80, 1190, q, HIS, .95, 1100, 1.6) for i, q in enumerate(stp)] + drips(900, 1700, .6), .12); hx, hy = pos['head']; glow_eyes(c, hx, hy, pos['r'], (1, 0))
    cross_(c, 850, 640, 120, t - stay.at(4) - .10); vignette(c, .5)
def s_sit(c, t, u, d):
    """Here is fine."""
    dn = ease(ramp(u, .0, .28)); px = 520 - 250 * ease(ramp(t, stay.at(11), stay.t1 + .02)); a = stay.at(12)
    def peb(k): c_ = k; oval(c_, px, FLOOR - 8 + 60 * ramp(t, a + .02, stay.t1), 20, 15, u * 9); fill_stroke(c_, rgb(RP), 7, INK)
    wide(c, t, [ring(HX, HY - 40, START['s_sit'] + .24, HIS, 1.0), ring(px, FLOOR, stay.at(11), HIS, .7)] + drips(), False, .12, look=(0, 0) if t < stay.at(11) else (-1.2, .8), z=1.12, zx=760, zy=1100, dy=-60, mood='calm', over=peb, lift=-60 * (1 - dn)); vignette(c, .5)
HITS = [.14, .38, .68, 1.02]
def s_pit(c, t, u, d):
    """Tok. Tok. Tok."""
    dep = lambda q: 260 + 2700 * (max(0, q) / d) ** 1.55; yy = dep(u); k_ = sum(1 for q in HITS if u > q); sd = 1 if k_ % 2 else -1; q0 = ([0] + HITS)[k_]; q1 = (HITS + [HITS[-1] + .40])[min(k_, 4)]; w = clamp((u - q0) / (q1 - q0)); gone = ramp(u, HITS[-1], d); px = lerp(540 - sd * 190, 540 + sd * 190, w) if k_ < 4 else lerp(540 + 190, 520, w); py = 800 + 34 * math.sin(math.pi * w) + 320 * gone; ps = 44 * (1 - .82 * gone)
    at = lambda i: (540 + (-1) ** i * 220, 800 - (yy - dep(HITS[i])))
    rs = [ring(*at(i), START['s_pit'] + q, HIS, 1.25 - .22 * i, 1900, 1.4) for i, q in enumerate(HITS)] + [ring(px, py, t - .22, HIS, .55 * (1 - gone), 1500, 1.0)]
    sonar(c, t, lambda k: (pit(k, yy, True), oval(k, px, py, ps, ps * .8, u * 8), fill_stroke(k, rgb(RP), 8, INK)), rs, .13, .24); oval(c, px, py, ps, ps * .8, u * 8); fillc(c, mix(HIS, (1, 1, 1), .3), .9 * (1 - .7 * gone))
    [text(c, 'TOK', at(i)[0] + (-1) ** i * 60, at(i)[1] - 70, 112 - 18 * i, HIS, stroke=14) for i, q in enumerate(HITS) if 0 < u - q < .5]; vignette(c, .5)

# ---------------- hello ----------------
def s_yell(c, t, u, d):
    """At the top of his voice."""
    tk = talk_amt(yell, t) if t > yell.at(3) - .05 else 0; a, b = yell.at(3), yell.at(4)
    face(c, t, [ring(500, 1060, a, HIS, 1.0, 1300, 1.8), ring(500, 1060, yell.at(5), HIS, 1.0, 1300, 1.8), ring(500, 1060, yell.at(6), HIS, .8, 1300, 1.8)], x=390, y=980, r=205, look=(1, -.5), talk=tk, mood='scared', hands=((-.92, 1.05), (.92, 1.05)) if t > a - .15 else ((-1.0, 3.2), (1.0, 3.2)), bends=(-1, 1) if t > a - .15 else (1, -1), base=.12, cx=420); soundword(c, 'HELLO?', 700, 560, 132, HIS, t - a, 1.7, 60, -110, -.08, .20); soundword(c, 'ANYBODY?', 742, 700, 104, HIS, t - yell.at(5), 1.5, 40, -60, -.05, .20); vignette(c, .5)
def s_e1(c, t, u, d):
    """And back it comes."""
    a, b = e1.t0, e1.at(2); wide(c, t, [ring(1100, 1050, a, HERS, 1.0, 1200, 1.9), ring(1100, 1050, b, HERS, 1.0, 1200, 1.9)] + drips(), False, .11, look=(1.2, -.2), z=1.10, zx=700, zy=1060, dy=-80, mood='calm', wide_=.95); soundword(c, 'HELLO?', 880, 590, 132, HERS, t - a, 1.7, -210, -40, .08); soundword(c, 'ANYBODY?', 850, 730, 112, HERS, t - b, 1.6, -240, -40, .05); vignette(c, .5)
def s_nice(c, t, u, d):
    """He likes it."""
    n = ease(ramp(t, just.at(4) - .05, just.at(4) + .2)); up = out_back((t - just.at(4)) / .3, 1.8)
    def ht(c): 
        if up > .05: c.save(); c.translate(800, 620 - 16 * math.sin(t * 5)); c.scale(130 * up, 130 * up); c.new_path(); c.move_to(0, .38); c.curve_to(-.62, -.05, -.42, -.56, 0, -.24); c.curve_to(.42, -.56, .62, -.05, 0, .38); c.close_path(); fill_stroke(c, HERS, .09, INK); c.restore()
    face(c, t, [ring(1000, 900, START['s_nice'] + .02, HERS, .9, 1200, 2.0), ring(500, 1100, just.at(4), HIS, .7, 900, 1.8)] + drips(200, 1300, .7), x=500, y=920, r=212, look=(lerp(0, .9, n), lerp(0, -.7, n)), mood='happy' if n < .5 else 'smug', eyes=True, wide_=.9, lid=.0 if n < .5 else .34, hands=((-1.25, 1.5), (1.0, 3.2)) if t < just.at(4) else ((-1.0, 3.2), (1.0, 3.2)), bends=(1, -1), tilt=.10 * n, after=ht); vignette(c, .5)

# ---------------- one, two, three ----------------
def s_wh(c, t, u, d):
    """Official equipment."""
    a = wh.at(4) - .10; k = out_back(ramp(t, a, a + .34), 1.4); sw = .16 * math.sin(t * 5) * math.exp(-max(0, t - a - .3)); y = lerp(1750, 900, k)
    def fn(k_):
        k_.save(); k_.translate(-140, -700); k_.scale(1.55, 1.55); chamber(k_, 420, True); k_.restore()
        if t < a: bust(k_, 540, 930, 205, t, mood='sad', halo=False, look=(0, .3), hands=((-.34, 1.28), (1.0, 3.2)), bends=(1, -1))
        else: line(k_, [(540 - 180 * math.cos(sw), y - 60), (470, -40)], 22, INK); line(k_, [(540 - 180 * math.cos(sw), y - 60), (470, -40)], 9, rgb('B9C0DC')); whistle15(k_, 560, y, 300, sw)
    sonar(c, t, fn, [ring(560, y, a + .16, HIS, 1.0, 1100, 1.9), ring(540, 1200, START['s_wh'] + .06, HIS, .8, 1000, 1.4)] + drips(300, 1300, .6), .12, .55 if t > a else .2)
    if t < a: glow_eyes(c, 540, 930, 205, (0, .3), 0)
    vignette(c, .5)
def bignum(c, s, x, y, size, col, u, rot=0.0, hold=9.0):
    if u <= 0: return
    k = out_back(u / .16, 2.2); c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(.02, k), max(.02, k)); glow(c, 0, -size * .35, size * 1.3, col, .32 * math.exp(-u * 2.5)); text(c, s, 0, 0, size, col, stroke=size * .10); c.restore()
def s_blow(c, t, u, d):
    """Three."""
    bl = max([math.exp(-((t - q - .12) * 9) ** 2) for q in B3] + [0]); mo = t > B3[0] - .22
    def ex(k): whistle15(k, 540 + 170, 930 + 126, 108, -.06 + .05 * bl, cord=False)
    face(c, t, [ring(720, 1040, q, HIS, 1.0, 1500, 1.3) for q in B3] + drips(200, 1300, .7), x=540, y=930, r=212, look=(.2, -.2), mood='shock' if mo else 'calm', extra=ex, hands=((-1.0, 3.2), (1.12, 1.05)), bends=(1, 1), base=.13, blink=1 if bl > .5 else 0, talk=0)
    [bignum(c, str(i + 1), 250 + 290 * i, 560, 250, HIS, t - q, -.06 + .06 * i) for i, q in enumerate(B3)]; vignette(c, .5)
def s_count(c, t, u, d):
    """Count along."""
    o = B4[3]; late = t > o; lk = ease(ramp(t, o + .12, o + .34)); rs = [ring(1100, 1040, q, HERS, .95, 1300, 1.4) for q in B4[:3]] + [ring(190, 900, o, ITS, 1.1, 1000, 2.2)]
    x, y, r = wide(c, t, rs, False, .10, look=(lerp(1.25, -1.3, lk), lerp(-.2, -.1, lk)), z=1.06, zx=560, zy=1050, dy=-60, mood='calm' if not late else 'shock', wide_=.95 + .10 * lk); [bignum(c, str(i + 1), 930 - 150 * (2 - i), 560, 210, HERS, t - q, .05) for i, q in enumerate(B4[:3])]; bignum(c, '4', 215, 700, 330, ITS, t - o, -.10); vignette(c, .5)
def s_only(c, t, u, d):
    """Wait."""
    k = ease(ramp(t, four.at(3), four.at(3) + .5)); face(c, t, [ring(-60, 900, START['s_only'] + .02, ITS, .55, 900, 2.0)] + drips(900, 1300, .7), x=540, y=930, r=238 + 40 * ease(u / d), look=(lerp(0, -1.3, k), 0), mood='scared', blink=1 if .55 < u < .65 else 0, base=.12); vignette(c, .55)

# ---------------- midnight ----------------
def s_cold(c, t, u, d):
    """Brrr."""
    ch_ = [ring(540, 1060, START['s_cold'] + .10 + .085 * i, HIS, .32, 700, .7) for i in range(int(d / .085))]; face(c, t, ch_ + drips(200, 1200, .8), x=540, y=930, r=210, mood='cold', sh=1.4, look=(0, .2), hands=((1.05, 1.95), (-1.05, 1.95)), bends=(-1, 1), base=.13); [text(c, 'BRRR', 800, 640 + 6 * math.sin(t * 50), 100, HIS, stroke=13)] if u > .5 else None; vignette(c, .5)
def s_bag(c, t, u, d):
    """Good evening."""
    a = bag.at(8) - .12; k = ease(ramp(t, START['s_bag'] + .25, a + .2)); cr = [ring(540 + 60 * math.sin(i * 2), 1330, START['s_bag'] + .12 + .17 * i, HIS, .55, 900, 1.0) for i in range(int(d / .17))]; pos = {}
    def fn(k_):
        k_.save(); k_.translate(-140, -700); k_.scale(1.55, 1.55); chamber(k_, 420, True); k_.restore()
        if k < 1: bust(k_, 540, 800, 164, t, mood='calm', halo=False, look=(0, 1), hands=((-1.35, 3.6 - 2.1 * k), (1.35, 3.6 - 2.1 * k)), bends=(1, -1))
        k_.save(); k_.translate(0, (1 - k) * 640); k_.rectangle(-60, 800 + 164 * 1.05 - 60 * (k >= 1), W + 120, 1200) if k < 1 else None; k_.clip() if k < 1 else None; bagged(k_, 540, 800 + 164 * 3.83, 800, 'him', t, face=-1, flat=True, crinkle=2.0 * (1 - ramp(t, a + .3, a + .8)), mood='smug', look=(0, 0), boots=False); k_.restore()
        if k < 1: k_.save(); k_.rectangle(-60, -60, W + 120, 800 + 164 * 1.02 + 60); k_.clip(); head(k_, 540, 800, 164, mood='calm', look=(0, 1), halo=False); k_.restore()
    sonar(c, t, fn, cr + drips(200, 1200, .5), .14, .30); glow_eyes(c, 540, 800, 164, (0, 1.0 - k), 1 if t > a + .30 and int((t - a) * 3) % 5 == 1 else 0, wide=.95, lid=.25 * k); vignette(c, .5)
def s_true(c, t, u, d):
    """It is on the list."""
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 820):
        c.set_source_rgb(.04, .03, .09); c.paint(); soft(c, 540, 800, 800, 800, rgb('FFD98A'), .22); c.save(); c.translate(540, 800); c.rotate(-.035); rr(c, -388, -430, 776, 860, 26); fillc(c, (0, 0, 0), .35); rrect_(c, -400, -446, 800, 860, 26, PAPER, 15); c.rectangle(-392, -438, 784, 158); fillc(c, '3E6A4A'); text(c, "CAVER'S LIST", 0, -324, 112, PAPER)
        for i, (w, icon) in enumerate((('HELMET', 1), ('3 LIGHTS', 0), ('TRASH BAG', 2))):
            y = -168 + 196 * i; k = out_back((t - START['s_true'] - .10 - .24 * i) / .2, 2); rrect_(c, -340, y - 52, 104, 104, 16, rgb('FFFFFF'), 10); text(c, w, -196, y + 34, 98, INK if icon != 2 else EMBER_D, align='l')
            if k > .05: (tick_(c, -286, y, 62 * 1.0, t - START['s_true'] - .10 - .24 * i) if icon else cross_(c, -288, y, 40, t - START['s_true'] - .10 - .24 * i))
        c.restore()
    vignette(c, .45)

# ---------------- 3 AM ----------------
def s_three(c, t, u, d):
    """Snoring lights the place up a little, too."""
    sn = [ring(HX, HY - 330, START['s_three'] + .15 + .78 * i, HIS, .55, 800, 1.5) for i in range(4)]; x, y, r = wide(c, t, sn + drips(300, 1180, .6), True, .10, blink=1, z=1.06, zx=700, zy=1060, dy=-60, mood='calm', eyes=True, tilt=.12 + .03 * math.sin(t * 4)); [text(c, 'Z', x - 120 - 60 * i - 10 * math.sin(t * 3 + i), y - 90 - 90 * i - 40 * ((u * 1.28) % 1), 76 + 22 * i, HIS, stroke=11) for i in range(3)]; vignette(c, .55)
def s_hello(c, t, u, d):
    """Right behind him."""
    a = e2.t0; wk = ramp(t, a + .16, a + .22); x, y, r = wide(c, t, [ring(1080, 1040, a, HERS, 1.15, 900, 2.2)] + drips(), True, .10, blink=0 if wk > .5 else 1, look=(0, 0) if t < a + .75 else (1.3, 0), z=1.14, zx=800, zy=1080, dy=-90, mood='shock' if wk > .5 else 'calm', wide_=1.0 + .18 * (1 - ramp(t, a + .22, a + .5)) * wk); soundword(c, 'HELLO?', 800, 640, 146, HERS, t - a, 1.7, -60, -50, .05, .22); vignette(c, .55)
def s_didnt(c, t, u, d):
    """Not him."""
    k = ease(ramp(u, .0, .22)); face(c, t, [ring(1120, 900, START['s_didnt'] - .1, HERS, .95, 900, 2.4)] + drips(200, 1200, .6), x=540, y=910, r=236, look=(1.2 * ease(ramp(t, didnt.at(3), didnt.t1 + .2)), 0), mood='shock', hands=((lerp(-1.0, -.10, k), lerp(3.2, .56, k)), (lerp(1.0, .16, k), lerp(3.2, .60, k))), bends=(1, -1), base=.17, blink=1 if .95 < u < 1.05 else 0); vignette(c, .5)

# ---------------- not a sound ----------------
def s_move(c, t, u, d):
    """Statue."""
    wide(c, t, [ring(HX, HY - 100, START['s_move'] + .03, HIS, .40, 700, .9)], True, .10, look=(1.2, 0), z=1.42, zx=780, zy=1120, dy=-170, mood='shock', wide_=1.05); vignette(c, .55)
def s_breathe(c, t, u, d):
    """Hhhp."""
    k = out_back(ramp(u, .02, .16), 1.6)
    def ex(k_): [(oval(k_, 540 + s_ * 170, 1010, 92 * k, 76 * k), fill_stroke(k_, MOON, 20)) for s_ in (-1, 1)] if k > .1 else None
    face(c, t, [ring(540, 1010, START['s_breathe'] + .02, HIS, .45, 800, .8)], x=540, y=900, r=250, look=(0, 0), mood='scared', extra=ex, base=.19, blink=0); vignette(c, .55)
def s_sound(c, t, u, d):
    """Not even that one."""
    f = quiet.at(11) - .16; v = ramp(t, f - .46, f); y = lerp(430, 1010, v * v); up = ease(ramp(t, f - .55, f - .1)); caught = t > f
    def fn(k): k.save(); k.translate(-140, -700); k.scale(1.55, 1.55); chamber(k, 100, True); k.restore(); stal(k, 600, 90, 230, 330, False, RB, 3, True); mitt15(k, 590, lerp(1700, 1150, up), 260, .06, 'solid', arm=True)
    sonar(c, t, fn, [], .20); glow(c, 600, y, 240, rgb('8FA8FF'), .35) if not caught else None; (oval(c, 600, y, 24, 32 + 14 * v), fillc(c, 'BFD4FF', .95)) if not caught else [oval(c, 600 + 26 * math.cos(q), 1022 - 30 * math.sin(math.pi * clamp((t - f) / .3)) + 10 * math.sin(q), 6, 6) or fillc(c, 'BFD4FF', .9 * (1 - ramp(t, f + .1, f + .4))) for q in (0, 1.6, 3.1, 4.7)]; oval(c, 600, 424, 12 + 8 * (1 - v) * (not caught), 14); fillc(c, 'BFD4FF', .9 if t < f - .46 else 0); vignette(c, .55)
BEAT1 = [quiet.at(12) - .02 + .92 * i for i in range(4)]; BEAT2 = [q + .38 for q in BEAT1]
def s_neither(c, t, u, d):
    """Two hearts."""
    hb = lambda B, x, y, col, p: [ring(x, y, q + e, col, p * (1 if e == 0 else .7), 520, .85) for q in B for e in (0, .21)]; wide(c, t, hb(BEAT1, HX, HY - 150, HIS, .85) + hb(BEAT2, 1190, HY - 150, HERS, .95), True, .055, look=(0, 0), z=1.0 + .05 * ease(u / d), zx=700, zy=1080, dy=-70, mood='shock', blink=1 if 1.25 < u < 1.35 else 0); vignette(c, .6)

# ---------------- a little light ----------------
def s_crack(c, t, u, d):
    """Morning, as far as they get one down here."""
    k = ease(ramp(t, sun.t0 + .30, sun.at(4) + .2)); z = 1.25 + .10 * ease(u / d); X, Y = 1478 - 938, 500
    with Cam(c, z, X, Y, 0, 270): chamber(c, 938); gloom(c, .985, [(X, Y, 90 + 190 * k, 260 + 160 * k, .95 * k, .1), (X - 180, Y + 420, 240, 520, .50 * k, .42)]); path(c, *[(p if p == 'Z' else (p[0], p[1] - 938, p[2])) for p in (('M', 1530, 338), ('L', 1490, 420), ('L', 1516, 470), ('L', 1468, 556), ('L', 1488, 604), ('L', 1452, 676), ('L', 1438, 598), ('L', 1450, 548), ('L', 1428, 470), ('L', 1462, 408), ('L', 1470, 330), 'Z')]); lgrad(c, 0, 340, 0, 670, ((0, 'FFF6D8', k), (1, 'FFD98A', k))); c.fill(); glow(c, X, Y, 520 * k + 1, rgb('FFE3A0'), .75 * k); shaft_of(c, X - 6, Y + 20, X - 560, Y + 1500, 60, 420, .95 * ease(ramp(t, sun.at(2), sun.at(6))), t)
    vignette(c, .5)
def s_fall(c, t, u, d):
    """It comes a long way down."""
    k = ease(ramp(u, 0, d - .2)); x1 = lerp(120, 470, k)
    with Cam(c, 1.04 + .04 * ease(u / d), 600, 1040, 0, -60):
        chamber(c, CX); bagged(c, HX, HY, 430, 'him', t, face=-1, look=(-1.1, .7), mood='shock'); gloom(c, .88, [(x1, FLOOR - 10, 330, 170, .98, 0), (lerp(1080, x1, .5), 860, 210, 640, .62, .62), (HX, 1060, 260, 320, .30 + .34 * k, 0)]); shaft_of(c, 1130, 380, x1, FLOOR, 110, 300, .95, t, floor=FLOOR + 10); soft(c, x1, FLOOR + 8, 240, 56, rgb('FFE9B0'), .85)
    glow_eyes(c, *_s(HX, HY - 430 * .785, 1.04 + .04 * ease(u / d), 600, 1040, -60), 430 * .205 * 1.06, (-1.1, .7)); vignette(c, .45)
def _s(x, y, z, zx, zy, dy=0): return zx + (x - zx) * z, zy + dy + (y - zy) * z
def lowlight(c, t, cx, bx, k=1.0):
    """The patch of sun on the floor, at bx in the picture."""
    floorclose(c, cx, False, t); gloom(c, .93, [(bx, 1120, 480, 400, .98 * k, 0), (bx, 1260, 600, 190, .85 * k, 0), (bx + 330, 560, 200, 800, .50 * k, .34)]); shaft_of(c, bx + 620, -60, bx, 1200, 190, 600, .85 * k, t, floor=1206); soft(c, bx, 1226, 430, 90, rgb('FFE9B0'), .62 * k)
def s_boots(c, t, u, d):
    """Those are his."""
    a = sun.at(19) - .16; bx = lerp(-330, 340, ease(ramp(t, START['s_boots'], a + .16)))
    with Cam(c, 1.0 + .05 * ease(u / d), 400, 1050): lowlight(c, t, 0, bx)
    vignette(c, .45)
def s_boots2(c, t, u, d):
    """Those are not."""
    a, b = sun.at(20) - .05, sun.at(26) - .06; k = ease(ramp(t, a, b)); w = ease(ramp(t, a, b + .06)); wig = 0
    with Cam(c, 1.0 + .07 * ease(ramp(t, b, START['s_she'])), 640, 1050): lowlight(c, t, 1330 * k, lerp(340, 610, w) + 0)
    vignette(c, .45)
def pair(c, t, cx=510.0, dark=.62, his=None, hers=None, holes=(), k=1.0, front=None):
    """Both of them, one column apart."""
    X = 1478 - cx; chamber(c, cx); shaft_of(c, X, 500, 560, FLOOR + 20, 70, 620, .85 * k, t, floor=FLOOR + 20); his, hers = dict(his or {}), dict(hers or {}); y1, y2 = HY - his.pop('up', 0), HY - hers.pop('up', 0); a = bagged(c, HIM15 - cx, y1, 430, 'him', t, face=-1, **his); b = bagged(c, HER15 - cx, y2, 430, 'her', t, face=1, **hers); gloom(c, dark * .82, [(540, 1090, 760, 520, .98 * k, 0), (820, 700, 230, 660, .62 * k, .30)] + list(holes)); shaft_of(c, X, 500, 560, FLOOR + 20, 70, 620, .20 * k, t, floor=FLOOR + 20); soft(c, 560, FLOOR + 14, 430, 60, rgb('FFE9B0'), .45 * k); wash(c, rgb('FFC46A'), .07 * k); glow(c, X, 500, 260, rgb('FFF0C0'), .9 * k); front(c) if front else None; return a, b
def s_she(c, t, u, d):
    """Hello."""
    a = she.at(0); b = she.at(1); tk = talk_amt(she, t); ln_ = ease(ramp(u, .0, .30))
    with Cam(c, 1.36 + .06 * ease(u / d), 540, 1010, 0, -40): pair(c, t, 510, .60, dict(lean=.15 * ln_, look=(1.3, 0), mood='shock', blink=1 if .9 < u < 1.0 else 0), dict(lean=-.15 * ln_, look=(-1.3, 0), talk=tk, mood='shock' if t < b - .1 else 'calm'))
    vignette(c, .36)
HA0 = laugh.t0 - .22; HA1 = [HA0 + .185 * i for i in range(40) if HA0 + .185 * i < laugh.at(12) + .02]; HA2 = [HA0 + .17 + .205 * i for i in range(40) if HA0 + .17 + .205 * i < laugh.at(15) + .04]; HA3 = [laugh.at(5) + .06 + .31 * i for i in range(60) if laugh.at(5) + .06 + .31 * i < TOTAL - .12]
def ha_(H_, t): return max([math.exp(-((t - q - .05) / .055) ** 2) for q in H_] + [0])      # how far a mouth is open and a belly is up
def has(c, t, H_, x, y, col, size=84, way=1, up=1.0, life=.80, a=1.0):
    """Laughter one can read. Every HA has its own lane, so they never pile up."""
    for i, q in enumerate(H_): soundword(c, 'HA', x + (i % 3 - 1) * size * 1.42 * (1 if way >= 0 else -1), y - (i % 2) * size * .42, size * (.86 + .24 * (i * 7 % 5) / 4), col, t - q, life, 0, -150 * up, .16 * math.sin(i * 1.7), .22, a=a)
def s_laugh(c, t, u, d):
    """The whole cave."""
    j1, j2 = ha_(HA1, t), ha_(HA2, t)
    with Cam(c, 1.16 + .05 * ease(u / d), 540, 1010, 0, -40): pair(c, t, 510, .56, dict(lean=.05 + .06 * math.sin(t * 8), look=(.4, -.3), mood='laugh', talk=j1, up=12 * j1, crinkle=1.2), dict(lean=-.05 + .06 * math.sin(t * 7.3), look=(-.4, -.3), mood='happy', up=12 * j2, crinkle=1.2)); has(c, t, HA1, 285, 720, HIS, 92, -1); has(c, t, HA2, 800, 720, HERS, 92, 1); has(c, t, HA3, 110, 900, ITS, 46, 1, .3, .9, .8)
    vignette(c, .34)
def s_youstop(c, t, u, d):
    """He is the first to hear it."""
    a = laugh.at(12) + .02; st_ = t > a; lk = ease(ramp(t, a + .16, a + .42))
    with Cam(c, 1.70 + .06 * ease(u / d), 330, 980, 180, -60): pair(c, t, 510, .66, dict(look=(-1.3 * lk, 0) if st_ else (.3, -.3), mood='shock' if t > a + .10 else ('calm' if st_ else 'laugh'), talk=0 if st_ else ha_(HA1, t), up=0 if st_ else 12 * ha_(HA1, t), crinkle=0 if st_ else 1.2), dict(mood='happy', crinkle=1.0, up=12 * ha_(HA2, t), lean=.04 * math.sin(t * 7.3)), k=.9)
    has(c, t, HA1, 480, 640, HIS, 108, 1); has(c, t, HA2, 890, 600, HERS, 84, 1, .7); has(c, t, HA3, 150, 900, ITS, 70, 1, .4, .95); vignette(c, .42)
def s_shestops(c, t, u, d):
    """And then she does."""
    a = laugh.at(15) + .04; st_ = t > a; lk = ease(ramp(t, a + .14, a + .40)); dim_ = ease(ramp(t, a + .1, TOTAL - 2.4))
    with Cam(c, lerp(1.70, 1.36, ease(ramp(t, a + .05, a + .5))), lerp(790, 540, ease(ramp(t, a + .05, a + .5))), 1000, lerp(-220, 0, ease(ramp(t, a + .05, a + .5))), -50): pair(c, t, 510, lerp(.60, .82, dim_), dict(look=(-1.3, 0), mood='shock'), dict(look=(-1.35 * lk, 0) if st_ else (-.3, -.3), mood='shock' if t > a + .08 else ('calm' if st_ else 'happy'), up=0 if st_ else 12 * ha_(HA2, t), crinkle=0 if st_ else 1.2), k=1 - .45 * dim_)
    has(c, t, HA2, 700, 620, HERS, 108, 1); has(c, t, HA3, 170, 850 - 120 * lk, ITS, 82, 1, .3, .95); vignette(c, .45 + .15 * dim_)
def s_end(c, t, u, d):
    """Look at it again. It is the first picture."""
    g = ease(ramp(t, end.at(2) - .05, end.t1 + .75)); rs = [ring(540, 900, q, ITS, .95, 1250, 1.5) for q in HA3 if q > START['s_end'] - 1.2]
    with Cam(c, 1.10 + .12 * ease(u / d), 540, 880): sonar(c, t, lambda k: passage(k, t, g, True, g), rs, .13, .22, mix(ITS, rgb('5468C8'), .5))
    has(c, t, HA3, 540, 870, ITS, 124, 1, 1.0, .95); out_ = ramp(t, TOTAL - .16, TOTAL - .08); wash(c, (.016, .014, .040), out_); vignette(c, .5)

SHOTS = [(0, s_beam), (DEAD, s_deep), (hook.at(7) - .10, s_echo), (call.t0 - .08, s_phone), (call.at(2) - .06, s_hand), (call.at(11) - .10, s_idea), (call.at(15) - .10, s_brain), (title.t0 - .06, s_title)]
SHOTS += [(stay.t0 - .08, s_feel), (stay.at(8) - .10, s_sit), (stay.t1 + .04, s_pit), (yell.t0 - .08, s_yell), (e1.t0 - .06, s_e1), (just.t0 - .04, s_nice), (wh.t0 - .08, s_wh), (wh.at(7) - .10, s_blow), (B4[0] - .14, s_count), (four.t0 - .04, s_only), (bag.t0 - .08, s_cold), (bag.at(4) - .10, s_bag), (bag.at(11) - .10, s_true),
          (three.t0 - .10, s_three), (e2.t0 - .05, s_hello), (didnt.t0 - .05, s_didnt), (quiet.t0 - .06, s_move), (quiet.at(4) - .08, s_breathe), (quiet.at(7) - .08, s_sound), (quiet.at(12) - .10, s_neither), (sun.t0 - .10, s_crack), (sun.at(8) - .10, s_fall), (sun.at(16) - .10, s_boots), (sun.at(20) - .12, s_boots2), (she.t0 - .08, s_she), (laugh.t0 - .27, s_laugh), (laugh.at(10) - .10, s_youstop), (laugh.at(13) - .10, s_shestops), (end.t0 - .08, s_end)]
START = {f.__name__: a for a, f in SHOTS}
STARTS = [a for a, _ in SHOTS] + [TOTAL]

def draw(c, t):
    c.set_source_rgb(.016, .014, .040); c.paint(); SUNNY[0] = ease(ramp(t, sun.at(8), sun.at(16)))
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore()
    if f is not s_title: night_clock(c, minute(t), M0, M1, 1.0 - ramp(t, TOTAL - .16, TOTAL - .08), math.exp(-((t - sun.t0 - .2) * 2.2) ** 2) * 1.6 if t > sun.t0 - .3 else 0)
    draw_caption(c, CH, t, CAP_Y, hide=('title',))

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/ep15_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
