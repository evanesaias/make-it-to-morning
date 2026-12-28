"""Episode 36. The tide traps him in a sea cave, and he does it right: not out through the surf, as high as he can, 911, wait. High tide is at 10:52. After that the water does not go down, it climbs after him, and at three in the morning the beach outside is dry and only this one piece of ocean has stayed. The ocean follows the moon, there is no moon in the sky tonight, and he has one for a head. Somebody with a light walks by outside, and it goes with him like a puppy. But the ocean only follows moons. The next evening he is at home, forty miles inland. He was. Facts: facts_ep36.md
python3 ep36.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots"""
import sys
from assets_seacave import *
from follow import night_tag, follow_button

NIGHT = 36
PLAN = [('hook', .10, .25), ('why', .08, .38), ('title', .36, .42), ('plan', .10, .35), ('high', .15, .42), ('mid', .10, .50), ('out', .15, .55), ('lean', .10, .55), ('moon', .15, .62), ('touch', .12, .85), ('light', .12, .40), ('go', .12, .60), ('sun', .18, .55), ('end', .15, 1.55)]
L, TOTAL = timeline('ep36', PLAN); TOTAL = round(TOTAL * 30) / 30; SAY['soft'] = SAY['narrator']; CH = [ch for ch in caption_chunks(L) if ch['key'] != 'title']
hook, why, title, plan, high, mid, out, lean, moon_, touch, light, go, sun, end = [L[k] for k, _, _ in PLAN]
def cut_(key, at): ch = [q for q in CH if q['key'] == key][-1]; ch['t1'] = min(ch['t1'], at)
M0, M1 = 1168, 1862      # 7:28 PM, 7:02 AM
CLOCK = clock([(0, 1168), (hook.t1, 1169), (why.t0, 1171), (why.t1, 1176), (plan.t0 - .1001, 1184), (plan.t0 - .10, 1190), (plan.t1, 1192), (high.t0 - .1001, 1193), (high.t0 - .10, 1372), (high.t1 + .2, 1372.9), (mid.t0 - .1001, 1373), (mid.t0 - .10, 1470), (mid.at(3), 1470.9), (mid.at(4), 1474), (mid.t1 + .3, 1481), (out.t0 - .1001, 1484), (out.t0 - .10, 1621), (out.t1, 1624), (lean.t0, 1626), (lean.t1, 1629), (moon_.t0, 1631), (moon_.t1, 1636), (touch.t0, 1638), (touch.t1 + .6, 1643), (light.t0 - .1001, 1644), (light.t0 - .10, 1690), (light.at(6), 1690.9), (light.t1, 1692), (go.t1 + .3, 1698), (sun.t0 - .1001, 1700), (sun.t0 - .10, 1862), (sun.t1, 1866), (TOTAL, 1868)])
START = {}; _now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def here(x): return x - START[_now[0]]
def lm(t, a, b, k=1.0): return k * math.exp(-(t - a) * b) if t > a else 0
def quake(u, a=9, f=61): return a * math.sin(u * f), a * .7 * math.sin(u * f * .83 + 1)
def cam(c, z, x, y, dx=0, dy=0, rot=0): return Cam(c, z, x, y, dx, dy, rot)
def blink_(u, *ts): return 1.0 if any(a < u < a + .11 for a in ts) else 0.0
def him(c, x, y, s, t, **k): k.setdefault('boots', 'old'); return him29(c, x, y, s, t, **k)
def three(c, t, f, L_, **k):
    """The three of them in the water. L_: (x, r, kind, look)."""
    for x, r, kd, lk in L_: y = f(x) + r * .10; ring36(c, x, y + r * .42, r, .7, t); seal36(c, x, y, r, t, kd, look=lk, **k)

# ---------------- evening: the tide shuts the door ----------------
def s_lock(c, t, u, d):
    """The first picture. The water already leans toward him."""
    j = lm(u, 0, 3.4); k = ease(ramp(u, .1, 1.7))
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 560, 930, *quake(u, 9 * j, 47)):
        P = cave36(c, t); shine36(c, 806, 690, 640, .50); ledge36(c, 640, 1010, 640, P, 3); growth36(c, 690, 1060, 1096, 1190, 3, .85, .8); spray36(c, 318, 1040, u + .20, 1.5, 5, 34); spray36(c, 520, 1090, u + .10, .9, 9, 20)
        him(c, 800, 1012, 486, t, mood='shock' if u < 1.1 else 'scared', look=(-1, .5), hands=((-.20, -.09), (.20, -.10)), lean=.10 * (1 - .5 * k), eyes_=0) if False else him(c, 800, 1012, 486, t, mood='shock' if u < 1.1 else 'scared', look=(-1, .5), hands=((-.21, -.08), (.21, -.09)), lean=.10 * (1 - .5 * k), blink=blink_(u, 1.35))
        f = sea36(c, t, 1236, 742, lerp(70, 150, k), 320, 12 + 16 * j, light=(780, 1120)); three(c, t, f, ((292, 74, 0, (1, -.6)), (474, 62, 1, (1, -.7)), (148, 48, 2, (1, -.5))), lid=.30, blink=blink_(u, .9)); [soft(c, x, f(x) + 26, 150, 20, (1, 1, 1), .55 * j) for x in (200, 420, 600)]
    vignette(c, .42)
def s_swim(c, t, u, d):
    """A seal knows better."""
    q = on(hook, 10); no = u - q; back = ease(ramp(u, q + .10, q + .40)); sh = math.sin(u * 15) * (1 - ramp(u, d - .15, d))
    with cam(c, lerp(1.03, 1.09, ease(u / d)), 560, 900, *quake(u, 11 * lm(u, q, 8), 53)):
        P = cave36(c, t, 'night', -150, 40); shine36(c, 720, 640, 640, .50); ledge36(c, 520, 1086, 760, P, 5); x = lerp(652, 742, back); f_ = ((-.13, 0), (.05, 0)) if back < .5 else ((-.09, 0), (.09, 0)); r = him(c, x, 1088, 660, t, facing=-1, feet=f_, lean=lerp(-.46, .10, back), crouch=lerp(.55, 0, back), hands=((-.27, -.13), (-.25, -.10)) if back < .5 else ((-.17, .12), (.15, .10)), mood='calm' if back < .5 else 'sad', look=(-1, .4)); goggles36(c, *r['head'], r['r'], lerp(1, 0, ease(ramp(u, q + .2, q + .5))))
        f = sea36(c, t, 1262, 600, 60, 380, 12, light=(700, 1190)); y = f(236) + 12; ring36(c, 236, y + 60, 128, .7, t); seal36(c, 236, y, 128, t, 0, look=(clamp(sh * 1.4, -1, 1), -.3), tilt=.10 * sh, lid=.34)
    cross_(c, 452, 830, 128, no); vignette(c, .40)
def s_out(c, t, u, d):
    """The way out, tried by a bucket."""
    b = u / d; hit = 1.42; fly = max(0, u - hit)
    with cam(c, lerp(1.50, 1.62, ease(b)), 330, 900, 210, 10, .012 * math.sin(u * 3)):
        P = cave36(c, t); ink = mink(.8); f = lambda x: surf36(x, t * 1.5, 1066, 330, 0, 300, 20)
        for i, (x, y, w_, h_) in enumerate(((118, 1100, 74, 210), (250, 1110, 58, 150), (430, 1112, 80, 250), (560, 1106, 60, 170))): R = random.Random(40 + i); crag36(c, [(x - w_, y + 40), (x - w_ * .7, y - h_ * .5), (x - w_ * .15, y - h_), (x + w_ * .30, y - h_ * .8), (x + w_ * .8, y - h_ * .3), (x + w_, y + 40)], ((0, y - h_, 0, y + 20), ((0, rgb('6C6AB4')), (.5, rgb('37306E')), (1, rgb('1A1744')))), R, 6, ink, 8)
        for a, x, s_ in ((.05, 110, .62), (.50, 560, .56), (.92, 250, .50), (hit, 430, .92), (hit + .5, 118, .5)): spray36(c, x, 1060, u - a + .02, s_, int(a * 90) + 3, 22)
        bx = lerp(700, 470, ease(ramp(u, 0, hit))); by = f(bx) - 26
        if fly <= 0: bucket36(c, bx, by, 78, -.25 + .22 * math.sin(u * 7))
        else: bucket36(c, 470 - 80 * fly, 1010 - 560 * fly + 760 * fly * fly, 78, -.25 - 13 * fly, .9, .9)
        sea36(c, t * 1.5, 1080, 330, 0, 300, 20, x0=-200, x1=900, glow_=.6, cont=5)
    vignette(c, .46)
def s_climb(c, t, u, d):
    """One step up, and another one."""
    k = ease(ramp(u, .10, .52)); k2 = ease(ramp(u, .66, 1.08)); up = (k + k2) / 2; x = lerp(lerp(716, 850, k), 1000, k2); y = lerp(lerp(1130, 958, k), 786, k2) - 60 * math.sin(math.pi * clamp(ramp(u, .10, .52))) - 60 * math.sin(math.pi * clamp(ramp(u, .66, 1.08))); st = ramp(u, .1, .52) % 1 or ramp(u, .66, 1.08) % 1
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 760, 900, -170, lerp(-20, 120, up)):
        P = cave36(c, t, 'night', 60, 60); shine36(c, x, y - 300, 620, .52); ledge36(c, 930, 784, 500, P, 11, 1500); ledge36(c, 786, 956, 600, P, 8, 1400); ledge36(c, 620, 1128, 800, P, 3, 1200); growth36(c, 660, 900, 1180, 1320, 3, .85, 1.1); growth36(c, 830, 1000, 1004, 1110, 6, .85, .45); star36(c, 742, 1236, 46, 'FF8A4C', .3); star36(c, 846, 1212, 34, 'B08CFF', .9)
        him(c, x, y, 430, t, feet=((-.12, -.12 * bool(st)), (.12, -.02)), hands=((.18, -.16), (.23, -.05)) if st else ((-.15, .16), (.16, .16)), lean=.16 * bool(st), mood='calm', look=(1, -.7)); sea36(c, t, 1372, 640, 50, 300, 12)
        for i in range(3): v = ease(ramp(u, .15 + .22 * i, .35 + .22 * i)); a = (560 + 118 * i, 930 - 150 * i); (c.save(), c.translate(*a), c.rotate(.70), c.scale(max(.01, v), max(.01, v)), poly(c, [(-34, 62), (-34, 0), (-74, 0), (0, -80), (74, 0), (34, 0), (34, 62)]), c.set_line_join(cairo.LINE_JOIN_ROUND), fill_stroke(c, SUN, 14), c.restore())
    vignette(c, .42)
def hold(c, x, y, r, h): c.save(); c.translate(*h); c.rotate(-.16); rr(c, -r * .20, -r * .52, r * .40, r * .92, r * .09); fill_stroke(c, rgb('2B2F5C'), r * .09); rr(c, -r * .145, -r * .44, r * .29, r * .72, r * .04); fillc(c, 'CFF4FF'); c.restore()
def s_call(c, t, u, d):
    """They say it, too."""
    q = on(why, 15); k = out_back(ramp(u, q - .10, q + .12), 1.7)
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 860):
        P = cave36(c, t, 'night', -330, 120); hx, hy, r = 560, 780, 170; shine36(c, hx, hy, 720, .50); bust(c, hx, hy, r, t, hands=(None, None), mood='calm', look=(-.8, .5) if u < q else (.4, .2), halo=False, talk=.8 * abs(math.sin(u * 13)) * (u < q - .15), blink=blink_(u, q + .2)); a = (hx + r * .82, hy + r * 1.75); hold(c, hx, hy, r, (hx + r * 1.12, hy + r * .10)); sleeve(c, a, (hx + r * 1.16, hy + r * .46), r, 1); sleeve(c, (hx - r * .82, hy + r * 1.75), (hx - r * 1.05, hy + r * 3.1), r, 1)
        f = sea36(c, t, 1452, 560, 80, 380, 12, light=(560, 1380)); three(c, t, f, ((118, 84, 1, (1, -.7)), (900, 80, 0, (-1, -.7)), (264, 54, 2, (1, -.8))), lid=.2)
    pill(c, 'STAY UP THERE', 540, 452, 74, k, INK, SAY['dispatcher']); vignette(c, .40)
def s_title(c, t, u, d):
    """From outside one sees a small light."""
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 560, 1180):
        P = cliff36(c, t); glow(c, 604, 1184, 300, rgb('AFC0FF'), .55); c.save(); c.rectangle(380, 1050, 340, 270); c.clip(); hero(c, 612, 1262, 150, facing=-1, mood='scared', look=(-1, 0), hands=((-.15, .19), (.13, .1)), halo=True); c.restore(); [spray36(c, x, 1290, (t * .8 + p) % 1.6, .46, int(p * 9) + 2, 14) for x, p in ((300, .2), (800, .9), (990, 1.3))]; sea36(c, t, 1286, 600, 26, 130, 13, light=(600, 1300), n=60, y1=2500)
    kd = ease(ramp(u, .02, .20)); c.rectangle(0, 0, W, 1000); lgrad(c, 0, 0, 0, 1000, ((0, (.02, .02, .12), .72 * kd), (.7, (.02, .02, .12), .46 * kd), (1, (.02, .02, .12), 0))); c.fill(); (title_words(c, u - .10, 640) if u > .10 else None); vignette(c, .36)
# ---------------- the plan ----------------
def curvebg(c, t):
    c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, H, ((0, '0A1040'), (.6, '14206A'), (1, '0A1244'))); c.fill(); [line(c, [(x, 380), (x, 1240)], 3, rgb('6E86D6'), .13) for x in range(90, 1000, 100)]
def s_high1(c, t, u, d):
    """How it will be."""
    q = on(plan, 4); k = ease(ramp(u, .02, .62))
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900):
        curvebg(c, t); f = curve36(c, t, .28 + .72 * k, y0=960, amp=380); y = f(330); hero(c, 330, y - 8, 230, mood='calm', look=(1, .2), hands=((-.15, .19), (.16, .10))); kp = out_back(ramp(u, q - .10, q + .12), 1.7); pill(c, 'HIGH 10:52 PM', 420, 470, 62, kp, INK, SUN); (line(c, [(330, 530), (330, 536 + 0 * kp)], 6, SUN, 0) if False else None)
    vignette(c, .30)
def s_high2(c, t, u, d):
    """And how it will go on: one only has to slide down."""
    q = on(plan, 10); s = ease(ramp(u, .18, q + .75)); x = lerp(330, 880, s)
    with cam(c, lerp(1.05, 1.10, ease(u / d)), 560, 900):
        curvebg(c, t); f = curve36(c, t, 1, y0=960, amp=380); sl = math.atan2(f(x + 6) - f(x - 6), 12); pill(c, 'LOW 5:05 AM', 800, 742, 54, out_back(ramp(u, .30, .50), 1.6), INK, AQ['edge']); y = f(x) - 8
        if .02 < s < .985: hero(c, x, y, 220, feet=((.10, -.02), (.19, -.06)), hands=((-.20, -.13), (.17, -.17)), crouch=.55, lean=-.25 + sl * .5, mood='happy'); [line(c, [(x - 90 - 26 * i, y - 40 - 46 * i), (x - 170 - 26 * i, y - 84 - 50 * i)], 8, PAPER, .6) for i in range(3)]
        else: hero(c, x, y, 220, mood='calm' if s < .1 else 'happy', look=(1, .3), hands=((-.20, -.16), (.20, -.16)) if s > .9 else ((-.15, .19), (.16, .10)))
        if s > .9: k = out_back(ramp(u, q + .72, q + .92), 1.8); (c.save(), c.translate(880, 856), c.scale(max(.01, k), max(.01, k)), rrect_(c, -78, -40, 156, 80, 12, rgb('39C46D'), 11), text(c, 'EXIT', 0, 22, 60, PAPER), c.restore())
    vignette(c, .30)
def s_boots(c, t, u, d):
    """It stops exactly there."""
    q = on(high, 2); k = ease(ramp(u, .0, q + .16)); over = 16 * math.exp(-max(0, u - q - .10) * 6) * math.cos(max(0, u - q - .10) * 16) if u > q + .10 else 0; y0 = lerp(1330, 1070, k) - over
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 560, 940):
        P = cave36(c, t, 'night', -420, 260); glow(c, 620, 500, 800, rgb('AFC0FF'), .42); ledge36(c, 190, 1016, 1200, P, 17, 1200, x1=1500); growth36(c, 260, 1060, 1110, 1330, 5, .9, 1.2); star36(c, 330, 1160, 64, 'FF8A4C', .2, .95, t * 2)
        for x, b_ in ((470, 0), (760, 1)): line(c, [(x - 4, 740), (x - 10, 300)], 128, INK); line(c, [(x - 4, 740), (x - 10, 300)], 88, rgb('3A3F70')); boot29(c, x, 1016, 330, .96, 1.0, 1, 0, 'ribbon' if b_ else 'yellow', 0, t)
        cx = lerp(1130, 960, ease(ramp(u, .2, q + .1))); crab36(c, cx, 1012, 92, t, u > q); sea36(c, t, y0, 600, 50, 420, 8, light=(600, 1000))
        if q + .06 < u: [ (c.new_path(), c.arc(560 + dx, 1018 - 90 * v + 120 * v * v, 9, 0, 7), fillc(c, AQ['edge'], 1 - v)) for dx in (-60, 40, 150) for v in [clamp((u - q - .06) * 2.0)] if v < 1]
    vignette(c, .36)
def crab36(c, x, y, s, t, fold=False):
    """It has come up, too."""
    c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); col = mt('FF6A5A', .95); w = math.sin(t * 16) * (0 if fold else 1)
    for k in (-1, 1):
        for i in range(3): a = .5 + .32 * i; line(c, [(k * .34, -.26), (k * (.54 + .10 * i), -.34 + .05 * i + .05 * w * (-1) ** i), (k * (.60 + .16 * i), 0)], .10, INK); line(c, [(k * .34, -.26), (k * (.54 + .10 * i), -.34 + .05 * i + .05 * w * (-1) ** i), (k * (.60 + .16 * i), 0)], .045, col)
        line(c, [(k * .22, -.62), (k * .24, -.86)], .09, INK); c.new_path(); c.arc(k * .24, -.90, .115, 0, 7); fill_stroke(c, (1, 1, 1), .055); c.new_path(); c.arc(k * .24 - .03, -.89, .05, 0, 7); fillc(c, INK); c.new_path(); c.arc(k * .62, -.62, .19, -math.pi * .30, math.pi * 1.30); c.line_to(k * .62, -.60); c.close_path(); fill_stroke(c, col, .07)
    oval(c, 0, -.36, .46, .32); fill_stroke(c, col, .075); c.restore()
def s_phew(c, t, u, d):
    """Exactly under his boots. He is glad, the others wait and see."""
    k = ease(ramp(u, .12, .42)); w = .02 * math.sin(u * 13) * k
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 600, 900):
        P = cave36(c, t, 'night', 0, 70); shine36(c, 800, 680, 640, .50); ledge36(c, 610, 1046, 700, P, 5, 1000); him(c, 782, 1048, 480, t, mood='happy' if u > .10 else 'scared', look=(0, .4), hands=((-.15, .17), (lerp(.17, .06 + w, k), lerp(.10, -.30, k))), tilt=-.06 * k); f = sea36(c, t, 1104, 700, 40, 340, 8, light=(760, 1060)); three(c, t, f, ((250, 80, 0, (1, -.5)), (424, 66, 1, (1, -.6)), (104, 54, 2, (1, -.5))), lid=.42, blink=blink_(u, .72))
        [(oval(c, 838 + 60 * v, 640 - 40 * v + 260 * v * v, 9, 13), fillc(c, AQ['edge'], 1 - v)) for v in [clamp((u - .5) * 1.6)] if 0 < v < 1]
    vignette(c, .42)
def s_still(c, t, u, d):
    """The tide has turned. His water has not."""
    q = on(mid, 1); a = ease(ramp(u, q + .02, q + .22)); lk = (1, .5) if u < q else (-.9, .9)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 900):
        P = cave36(c, t, 'night', 40, 100); shine36(c, 720, 640, 640, .50); ledge36(c, 520, 1100, 760, P, 5, 1000); px, py = 742 + 480 * .215, 1102 - 480 * .60; r = him(c, 742, 1102, 480, t, mood='calm' if u < q else 'sad', look=lk, hands=((-.15, .17), (.20, -.02)), blink=blink_(u, q + .55)); phone(c, px + 10, py - 46, .135, .16, lambda c_: (c_.rectangle(-300, -540, 600, 1080), fillc(c_, '14287A'), text(c_, 'TIDE', 0, -250, 190, PAPER), text(c_, 'FALLING', 0, -80, 128, rgb('8DFCEB')), poly(c_, [(-150, 40), (150, 40), (0, 350)]), fillc(c_, rgb('8DFCEB')))); c.new_path(); c.arc(px + 4, py + 10, 21, 0, 7); fill_stroke(c, EMBER, 10)
        f = sea36(c, t, 1150, 660, 74, 330, 9, light=(700, 1080)); three(c, t, f, ((292, 78, 0, (1, -.6)), (456, 64, 1, (1, -.7)), (150, 52, 2, (1, -.5))), lid=.42, blink=blink_(u, q + .4))
    vignette(c, .42)
def s_up(c, t, u, d):
    """He takes a step up. After a moment, so does the water."""
    q0, q1 = on(mid, 6), on(mid, 9); k = ramp(u, q0 - .06, q0 + .30); w = ramp(u, q1 - .02, q1 + .30); hop = math.sin(math.pi * k) * 70; x, y = lerp(690, 872, ease(k)), lerp(1088, 906, ease(k)) - hop; W_ = out_back(w, 1.3); y0 = lerp(1158, 984, W_)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 620, 930, -40, lerp(0, 66, ease(k)), .01 * lm(u, q1 + .28, 8) * math.sin(u * 50)):
        P = cave36(c, t, 'night', 40, 40); shine36(c, x, y - 280, 620, .52); ledge36(c, 800, 904, 640, P, 9, 1500); ledge36(c, 560, 1086, 900, P, 4, 1300); him(c, x, y, 430, t, feet=((-.10, -.10 * (0 < k < 1)), (.12, 0)), hands=((-.14, .16), (.20, -.14)) if 0 < k < 1 else ((-.15, .14), (.17, .10)), lean=.14 * math.sin(math.pi * k), mood='calm' if u < q1 else 'shock', look=(1, -.6) if k < .9 and u < q0 + .4 else (-.9, .9))
        f = sea36(c, t, y0, x - 60, 60 + 40 * lm(u, q1 + .20, 5), 300, 10 + 14 * lm(u, q1 + .1, 4), light=(x - 40, y0 - 40)); three(c, t, f, ((250, 76, 0, (1, -.8 if W_ < .5 else -.2)), (420, 62, 1, (1, -.8 if W_ < .5 else -.2)), (100, 50, 2, (1, -.6))), lid=.36 if u < q1 else .05, up=1 + .25 * lm(u, q1 + .16, 6))
    vignette(c, .42)
# ---------------- three in the morning ----------------
def s_look(c, t, u, d):
    """Past the rock."""
    k = ease(ramp(u, .02, .42)); x = lerp(1010, 640, k)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 820):
        P = cave36(c, t, 'night', -330, 120, True); shine36(c, x, 780, 700, .52); bust(c, x, 800, 176, t, hands=(None, None), mood='calm' if u < .85 else 'shock', look=(-1.2, 0), halo=False, tilt=-.10 * k); sleeve(c, (x - 144, 1108), (x - 172, 680), 176, 1); R = random.Random(4); crag36(c, [(880, 300), (1300, 260), (1300, 2100), (800, 2100), (842, 1500), (790, 1180), (850, 860), (820, 600)], ((800, 0, 1200, 0), ((0, rgb('37306E')), (1, rgb('16133C')))), R, 10, mink(.8), 12); cracks36(c, R, (850, 420, 1160, 1800), 16, rgb('5A52A4'), .5, 8)
    vignette(c, .40)
def s_dry(c, t, u, d):
    """Nothing but sand."""
    with cam(c, lerp(1.10, 1.0, ease(u / d)), 540, 940):
        P = beach36(c, t, 'night', 880); [soft(c, x, 896, 120, 8, (1, 1, 1), .20 + .10 * math.sin(t * 2 + x)) for x in (200, 520, 860)]; b = bucket36(c, 690, 1120, 120, 1.35, .9, .25); crab36(c, 500 + 34 * math.sin(u * 2.2), 1168, 70, t); star36(c, 250, 1190, 56, 'FF8A4C', .5, .85); star36(c, 880, 1040, 34, 'B08CFF', .2, .8)
        [soft(c, x, y + 8, s_ * .9, s_ * .22, (.02, .03, .12), .5) for x, y, s_ in ((690, 1170, 110), (250, 1230, 70))]
    c.save(); R = random.Random(8); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.new_path(); c.rectangle(-60, -60, W + 120, H + 120); M = [(70, 2100), (40, 1500), (84, 1080), (140, 760), (300, 520), (560, 440), (800, 510), (950, 760), (1010, 1080), (1034, 1500), (1010, 2100)]; [c.line_to(*p) if i else c.move_to(*p) for i, p in enumerate(smooth36(M, 5))]; c.close_path(); c.set_source_rgb(*rgb('0E0B2C')); c.fill_preserve(); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.restore(); poly(c, smooth36(M, 5), False); c.set_source_rgba(*rgb('4A438E'), .8); c.set_line_width(16); c.stroke(); vignette(c, .36)
def s_stayed(c, t, u, d):
    """The whole picture."""
    q, q2 = on(out, 13), on(out, 15); k = ease(ramp(u, .0, q + .10)); z = lerp(2.5, 1.0, k); X, Y = lerp(860, 540, k), lerp(960, 960, k)
    with cam(c, z, X, Y, 540 - X, 960 - Y - 20 * k):
        P = cut36(c, t); shine36(c, 880, 900, 260, .55); f = incave36(c, t); [line(c, [(x - 34, 1130 + y), (x + 34, 1130 + y)], 5, AQ['edge'], .5) for x, y in ((-20 + 12 * math.sin(t), 14), (70 + 10 * math.sin(t * 1.3), 26))]; ink = mink(.8); him(c, 912, 1006, 190, t, mood='scared', look=(-1, .5), hands=((-.17, .06), (.16, .10))); [seal36(c, x, f(x) + 3, r, t, kd, look=(-1, .2) if u > q else (1, -.4), lid=.3) for x, r, kd in ((620, 27, 0), (706, 23, 1), (556, 19, 2))]
        kq = out_back(ramp(u, .55, .78), 1.6); pill(c, 'THE OCEAN', 196, 1078, 40, kq * (k > .6), INK, PAPER); (line(c, [(120, 1112), (60, 1138)], 7, PAPER, kq) if k > .6 else None); pill(c, 'THIS PART', 690, 884, 44, out_back(ramp(u, q - .06, q + .16), 1.8), INK, AQ['edge']); (line(c, [(716, 922), (748, 1010)], 7, AQ['edge']) if u > q + .05 else None)
    vignette(c, .34)
# ---------------- it does what he does ----------------
def knob36(c, x, y, w, P, seed=2): R = random.Random(seed); r_ = P['rock']; crag36(c, [(x - w * .5, y), (x + w * .5, y - 6), (x + w * .72, y + 300), (x + w * .9, y + 900), (x - w * .9, y + 900), (x - w * .70, y + 280)], ((0, y, 0, y + 420), ((0, r_[0]), (.2, r_[1]), (1, r_[3]))), R, 7, mink(P['lit']), 11); line(c, [(x - w * .48, y + 7), (x + w * .48, y + 2)], 12, mix(rgb(r_[0]), (1, 1, 1), .32), .85); cracks36(c, R, (x - w * .5, y + 40, x + w * .3, y + 300), 6, rgb(r_[3]), .7, 7)
def front36(c, t, u, hx, hh, x, y, s, seals, amp=10, lid=.36, **k):
    P = cave36(c, t, 'night', -470, 150, True); shine36(c, x, y - 300, 640, .52); knob36(c, 540, 1010, 330, P); him(c, x, y, s, t, **k); f = sea36(c, t, 1360, hx, hh, 300, amp, light=(x, 1080)); three(c, t, f, seals, lid=lid); return f
def s_lean(c, t, u, d):
    """Left."""
    q0, q1 = on(lean, 1), on(lean, 4); a = out_back(ramp(u, q0 - .04, q0 + .26), 1.4); b = out_back(ramp(u, q1 - .04, q1 + .30), 1.5); hx = 540 - 300 * b
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 960): front36(c, t, u, hx, 318 - 20 * b, 540 - 30 * a, 1012, 500, ((112, 74, 0, (1 if b < .5 else .4, -.6)), (930, 80, 1, (-1, -.6)), (262, 56, 2, (1 if b < .5 else .3, -.7))), 10 + 10 * lm(u, q1 + .2, 4), lean=-.52 * a, hands=((-.26, .03 * a), (.13, -.12 * a)), feet=((-.10, 0), (.14, -.06 * a)), mood='calm' if u < q1 + .1 else 'shock', look=(-1, .7) if u > q1 - .1 else (0, .5), facing=-1)
    vignette(c, .40)
def s_duck(c, t, u, d):
    """Down. It takes the three of them a moment."""
    q0, q1 = on(lean, 7), on(lean, 9); a = ease(ramp(u, q0 - .04, q0 + .22)) - .16 * ease(ramp(u, q1 + .30, q1 + .55)); b = ease(ramp(u, q1 - .02, q1 + .20)); x = 540
    with cam(c, lerp(1.06, 1.12, ease(u / d)), 540, 960):
        P = cave36(c, t, 'night', -470, 150, True); shine36(c, x, 720 + 240 * a, 640, .52); him(c, x, 1012 + 332 * a, 500, t, mood='calm' if a < .3 else 'scared', look=(0, .5) if u < q1 else (.9 * math.sin(u * 7), .5), hands=((-.17, .12), (.17, .12)), feet=((-.10, 0), (.10, 0)), blink=blink_(u, q0 + .42)); knob36(c, 540, 1010, 330, P); f = sea36(c, t, 1360, 540, lerp(318, 70, b), 300, 10 + 24 * lm(u, q1 + .15, 4), light=(x, 1080))
        for x_, r, kd, dl in ((112, 76, 0, 0), (930, 84, 1, .05), (262, 57, 2, .11)):
            v = u - q1 - .06; hang = .26 + dl; top = surf36(x_, t, 1360, 540, 318, 300, 0) + r * .1; sf = f(x_) + r * .1
            if 0 < v < hang + .16: y = lerp(top, sf, ramp(v, hang, hang + .16) ** 2); whole36(c, x_, y, r, t, kd, .10 * (kd - 1) * math.sin(v * 20), look=(0, .7) if v > .1 else (0, -.4), lid=0, open_=.9 if v > .18 else 0)
            else: ring36(c, x_, f(x_) + r * .5, r, .7, t); seal36(c, x_, sf, r, t, kd, look=(0, -.4), lid=.36 if v <= 0 else .5, up=1 - .5 * lm(v, hang + .16, 5) if v > 0 else 1)
            splash(c, x_, f(x_) + 6, v - hang - .13, .36, 4 + kd, col=AQ['edge'], dur=.6)
    vignette(c, .40)
# ---------------- the reason ----------------
def s_follow(c, t, u, d):
    """It has always done that."""
    k = u / d; ang = lerp(-2.55, -.62, ease(k * .9 + .05))
    with cam(c, lerp(1.0, 1.06, k), 540, 860):
        c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, H, ((0, '03051C'), (.5, '0A1244'), (1, '050A2C'))); c.fill(); R = random.Random(3); [(c.new_path(), c.arc(R.uniform(-60, W + 60), R.uniform(0, H), 1.2 + 3 * R.random() ** 3, 0, 7), fillc(c, (1, 1, .97), R.uniform(.3, 1))) for _ in range(150)]; c.new_path(); c.arc(540, 900, 236 * 1.72, 0, 7); c.set_dash([4, 26]); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(6); c.set_source_rgba(1, 1, 1, .35); c.stroke(); c.set_dash([]); earth36(c, t, 540, 900, 236, ang, d=1.72, mr=.30, lean=.32)
    vignette(c, .30)
def s_sky(c, t, u, d):
    """It has come up through the hole in the roof, to look for it."""
    q = on(moon_, 11); a = math.sin(u * 3.0 - .2); x, y = 540 + 190 * a, lerp(1120, 800, out_back(ramp(u, .02, .36), 1.2)) - 20 * math.sin(u * 5)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900):
        put36(c, once36(('hilltop',), 1560, 2360, hilltop36), -240, -220); c.save(); poly(c, [(-400, -400), (1500, -400), (1500, 1290), (868, 1300), (800, 1330), (660, 1350), (540, 1354), (420, 1350), (280, 1330), (212, 1300), (-400, 1290)]); c.clip(); ocean36(c, t, (540, 1300), (x, y), 138, 1 if a > 0 else -1, (90 * a, 0), 1.7, back=1, ear=.75 + .25 * math.sin(u * 6), tilt=.16 * a); c.restore(); [line(c, [(x_, 1286), (x_ + g, 1286 - h_)], 7, rgb('2C4A86')) for x_, g, h_ in ((250, -8, 40), (300, 6, 56), (356, -4, 38), (430, 8, 50), (690, -8, 52), (760, 5, 40), (812, -6, 58), (860, 8, 42))]
    vignette(c, .34)
def hilltop36(c):
    P = TOD36['night']; sky36(c, P, 1560, 1700, 91, n=330); c.translate(240, 220); R = random.Random(6); c.rectangle(-240, 1030, 1560, 220); lgrad(c, 0, 1030, 0, 1250, ((0, P['sea'][0]), (.4, P['sea'][1]), (1, P['sea'][2]))); c.fill(); path(c, ('M', -240, 1210), ('C', 100, 1130, 300, 1190, 540, 1180), ('C', 800, 1170, 1000, 1120, 1320, 1200), ('L', 1320, 2200), ('L', -240, 2200), 'Z'); lgrad(c, 0, 1130, 0, 1800, ((0, '2C4A86'), (.3, '1D3266'), (1, '101C44'))); c.fill(); [line(c, [(x, y), (x + R.uniform(-9, 9), y - 14 - 40 * (y - 1160) / 800)], 3 + 5 * (y - 1160) / 800, rgb('45669E'), .6) for x, y in [(R.uniform(-230, 1310), 1190 + 760 * R.random() ** 1.4) for _ in range(190)]]; oval(c, 540, 1300, 330, 60); fillc(c, '0A1030')
def two36(c, t, u, z, hx, hy, r, ox, oy, orr, ear, moon, look, ohappy=0.0, mood='calm', look2=(0, 0), blink=0.0, y0=1216, tilt=0.0, hand=None, talk=0.0):
    """The two of them, face to face."""
    P = cave36(c, t, 'night', -250, 90, True); shine36(c, hx, hy, 760, .55); bust(c, hx, hy, r, t, hands=(None, None), mood=mood, look=look, halo=True, blink=blink, tilt=tilt, talk=talk)
    ocean36(c, t, (900, 1290), (ox, oy), orr, -1, (110, 40), 1.9, look=look2, ear=ear, moon=moon, happy=ohappy)
    if hand: sleeve(c, (hx - r * .82, hy + r * 1.75), hand, r, 1)
    return sea36(c, t, y0, 860, 70, 300, 9, light=(hx, y0 + 30))
def s_found(c, t, u, d):
    """One can see it in its eyes."""
    q = on(moon_, 19); k = out_back(ramp(u, .02, .42), 1.2); me = ease(ramp(u, q + .10, q + .34))
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 560, 800):
        two36(c, t, u, 1, 300, 800, 178, lerp(980, 762, k), lerp(1010, 760, k), 176, lerp(.0, 1.0, ease(ramp(u, .30, .52))), ease(ramp(u, .25, .5)), (1, 0) if u < q + .5 else (.2, .1), 0, 'shock' if u < q + .25 else 'calm', (-.6, .1), hand=(lerp(120, 262, me), lerp(1290, 1130, me)), y0=1316)
        c.save(); c.rectangle(0, 1330, W, 700); c.clip(); a = .55 * ease(ramp(u, .2, .5)); [oval(c, 300 + 9 * math.sin(t * 3 + i), 1500 + (i - 5) * 26, 170 * math.sqrt(max(.02, 1 - ((i - 5) / 6.2) ** 2)), 9) or fillc(c, 'EEF1FF', a) for i in range(11)]; c.restore()
    vignette(c, .34)
AGES = (0, 1, 2, 3)
def s_ages(c, t, u, d):
    """Four times the same."""
    b = [0, on(touch, 3) + .10, on(touch, 6) + .06, on(touch, 8) - .04, 99]; i = max(j for j in range(4) if u >= b[j]); v = u - b[i]
    with cam(c, lerp(1.02, 1.08, ease(v / .9)), 720, 760): age36(c, t, i, v)
    a = 1 - clamp(v / .10)
    if i and a > 0: wash(c, (.75, .98, .96), .35 * a)
def s_touch(c, t, u, d):
    """Very carefully."""
    q = on(touch, 16); k = ease(ramp(u, .0, q - .02)); w = u - q - .06; hp = w > .10; x = lerp(840, 612, k) + (20 * math.exp(-max(0, w) * 5) * math.sin(max(0, w) * 14) if w > 0 else 0); y = lerp(800, 776, k)
    with cam(c, lerp(1.06, 1.20, ease(u / d)), 480, 800):
        f = two36(c, t, u, 1, 300, 800, 178, x, y, 176, lerp(.4, .15, k) if w < 0 else .75 + .25 * math.sin(u * 16) * math.exp(-w), 1.0, (1, 0), float(hp), 'calm' if w < .02 else 'happy', (-.7, .1), blink=0, tilt=.0 if w < 0 else -.05 * math.exp(-w * 3), y0=1316)
        if w > 0:
            for i in range(3):
                v = w * 1.5 - i * .22
                if 0 < v < 1.6: c.new_path(); c.arc(x - 178, y + 14, 60 + 420 * v, 0, 7); c.set_source_rgba(*rgb('F4F6FF'), .55 * max(0, 1 - v / 1.6)); c.set_line_width(16 * (1 - v / 1.8)); c.stroke()
            R = random.Random(5); [(oval(c, x - 180 + 300 * math.cos(a) * z, y - 20 + 260 * math.sin(a) * z + 200 * z * z, 9, 12), fillc(c, AQ['edge'], 1 - z)) for a in [R.uniform(-2.8, -.3) for _ in range(12)] for z in [clamp(w * 1.5)] if z < 1]
    vignette(c, .32)
# ---------------- ten past four ----------------
def s_asleep(c, t, u, d):
    """The two of them, until a light goes over their faces."""
    g = ease(ramp(u, .45, d)); up = ease(ramp(u, d - .55, d - .25)); br = 6 * math.sin(t * 1.9)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 500, 860):
        P = cave36(c, t, 'night', -250, 90, True); shine36(c, 330, 840, 760, .50); glow(c, lerp(-300, 60, g), 900, 720, SUN, .55 * g); bust(c, 330, 850 + br, 178, t, hands=(None, None), mood='calm', blink=1, tilt=.20, halo=True); ocean36(c, t, (900, 1330), (640, 836 + br), 172, -1, (120, 60), 1.9, ear=1.0 * up, blink=1.0 if u < d - .28 else 0, look=(-1, 0), tilt=-.10 * (1 - up)); f = sea36(c, t, 1330, 860, 50, 300, 7, light=(330, 1350))
        three(c, t, f, ((150, 74, 0, (0, .4)), (960, 82, 1, (0, .4))), lid=.6, blink=1)
        [text(c, 'Z', 470 + 54 * i + 10 * math.sin(t * 2 + i), 600 - 74 * i - 26 * ((t * .7 + i * .33) % 1), 44 + 14 * i, PAPER, stroke=8) for i in range(3) if up < .3]; wash(c, SUN, .10 * g)
    vignette(c, .40)
def rim36(c, col='0E0B2C', edge='4A438E'):
    M = smooth36([(40, 2100), (20, 1500), (60, 1080), (120, 760), (290, 520), (560, 430), (820, 510), (970, 760), (1030, 1080), (1056, 1500), (1040, 2100)], 5); c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.new_path(); c.rectangle(-300, -300, W + 600, H + 600); [c.line_to(*p) if i else c.move_to(*p) for i, p in enumerate(M)]; c.close_path(); c.set_source_rgb(*rgb(col)); c.fill(); c.restore(); poly(c, M, False); c.set_source_rgba(*rgb(edge), .8); c.set_line_width(16); c.stroke()
def s_walker(c, t, u, d):
    """He does not look in."""
    x = lerp(940, 380, u / d)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 960):
        P = beach36(c, t, 'night', 880); glow(c, x - 30, 1010, 520, SUN, .22); oval(c, x, 1212, 260, 26); fillc(c, SUN_L, .20); c.new_path(); c.move_to(x + 10, 1070); c.curve_to(x + 180, 1200, x + 420, 1190, 1400, 1236); c.set_source_rgb(*RIB); c.set_line_width(7); c.stroke(); [print29(c, x + 60 + 74 * i, 1214 + (16 if i % 2 else 0), 44, -1.57, 1 if i % 2 else -1, dict(dark='0C1540'), .9) for i in range(1, 9)]; carrier(c, x, 1212, 400, t, 1, -1)
    rim36(c); sea36(c, t, 1470, 540, 90, 420, 10, light=(540, 1500)); vignette(c, .34)
def s_turns(c, t, u, d):
    """Four heads, one direction."""
    q = on(light, 12); k = ease(ramp(u, q - .04, q + .20)); f_ = 1 if k < .5 else -1; hx = 520 if f_ > 0 else 500; lk = (1, -.4) if k < .5 else (-1, -.2)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900):
        P = cave36(c, t, 'night', 0, 40, True); glow(c, 250, 980, 420, SUN, .34 * ease(ramp(u, .1, q))); shine36(c, 850, 640, 560, .50); ledge36(c, 716, 1006, 640, P, 3, 1000); him(c, 868, 1008, 470, t, mood='happy' if k < .5 else 'calm', look=(-1, 0) if k > .3 else (-.8, .2), hands=((-.19, .02), (.15, .16)) if k < .5 else ((-.15, .16), (.15, .16)), facing=-1)
        ocean36(c, t, (560, 1250), (hx, 790), 128, f_, (-60 * f_, 0), 1.9, ear=lerp(.2, 1.0, k), happy=float(k < .3 and u < q - .15), look=(-.2, 0)); f = sea36(c, t, 1230, 560, 90, 260, 10, light=(560, 1160)); three(c, t, f, ((230, 74, 0, lk), (384, 60, 1, lk), (100, 48, 2, lk)), lid=.3 if k < .5 else 0)
    vignette(c, .40)
def s_puppy(c, t, u, d):
    """With passengers."""
    X = 230 * u
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 1000):
        P = beach36(c, t, 'night', 880, dx=120 - X); x = 356; f = pup36(c, x, 1226, 560, t); [lying36(c, *f(v), s_, t * 1.6 + i, kd, 1, look=(1, -.2), lid=.1, hd=.26, lit=.95) for i, (v, s_, kd) in enumerate(((-.27, 186, 0), (-.03, 140, 2)))]; xx = 880; glow(c, xx, 1020, 460, SUN, .22); oval(c, xx, 1222, 220, 22); fillc(c, SUN_L, .20); [print29(c, q_, 1222 + (12 if i % 2 else 0), 40, 1.57, 1 if i % 2 else -1, dict(dark='0C1540'), .9) for i in range(9) for q_ in [xx - 40 - 96 * i - X % 192] if q_ > 700]; carrier(c, xx, 1218, 400, t, 1, 1); c.new_path(); c.move_to(xx - 20, 1070); c.curve_to(xx - 110, 1180, xx - 300, 1240, -300, 1262); c.set_source_rgb(*RIB); c.set_line_width(7); c.stroke()
    vignette(c, .32)
def floor36(c, t, P, y=1206):
    """What was under the water."""
    path(c, ('M', -300, y + 30), ('C', 0, y, 300, y - 14, 640, y + 6), ('C', 900, y + 20, 1100, y, 1400, y + 10), ('L', 1400, 2300), ('L', -300, 2300), 'Z'); lgrad(c, 0, y - 10, 0, y + 620, ((0, '6D7CC4'), (.2, '475596'), (1, '1A2356'))); c.fill(); R = random.Random(12)
    for i in range(12): v = R.random(); X, Y = R.uniform(-60, 1140), y + 60 + 560 * v; a, b = 60 + 120 * v, 9 + 20 * v; oval(c, X, Y, a, b); lgrad(c, 0, Y - b, 0, Y + b, ((0, '8FA8F0', .9), (1, '2A4490', .9))); c.fill(); oval(c, X - a * .2, Y - b * .3, a * .4, b * .18); fillc(c, (1, 1, 1), .5)
def s_empty(c, t, u, d):
    """Two are left, and one of them is thinking."""
    q = on(go, 12); k = ease(ramp(u, q - .16, q + .12))
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 600, 900):
        P = cave36(c, t, 'night', 0, 0, True); glow(c, 210, 960, 260, SUN, .40 * (1 - ramp(u, 0, 1.3))); shine36(c, 720, 700, 620, .55 + .15 * k); ledge36(c, 880, 900, 500, P, 3, 900); floor36(c, t, P, 1190); star36(c, 210, 1296, 60, 'FF8A4C', .3); star36(c, 930, 1330, 44, 'B08CFF', .8); r_ = him(c, 690, 1240, 560, t, mood='calm', look=(-1, 0) if u < q - .1 else (.2, .7), hands=((-.15, .17), (.15, .17)) if k < .02 else ((-.15, .17), (0, .12)), blink=blink_(u, q + .30), facing=-1); (hd_ := r_['head'], sh_ := r_['shoulder'], h_ := (lerp(sh_[0] + 84, hd_[0] + 66, k), lerp(sh_[1] + 95, hd_[1] + 60, k)), line(c, [(sh_[0] + 8, sh_[1] + 26), (sh_[0] + 96, sh_[1] + 40), h_], 49, INK), line(c, [(sh_[0] + 8, sh_[1] + 26), (sh_[0] + 96, sh_[1] + 40), h_], 27, TEAL), c.new_path(), c.arc(*h_, 24, 0, 7), fill_stroke(c, EMBER, 11)) if k >= .02 else None; lying36(c, 330, 1254, 300, t, 1, -1, look=(.4, -.5) if u > q - .3 else (-1, 0), lid=.45, blink=blink_(u, .4))
        [(oval(c, x, y0 + 900 * v * v, 6, 10), fillc(c, AQ['edge'], .9)) for x, y0, p in ((420, 420, .1), (830, 380, .5), (980, 460, .8)) for v in [(t * .9 + p) % 1]]
    vignette(c, .40)
def s_who(c, t, u, d):
    """Bare feet, and something without feet."""
    a = ramp(u, 0, d)
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 600, 940):
        P = beach36(c, t, 'night', 880); gx = lerp(660, 770, a); glow(c, gx + 30, 890, 250, SUN, .75 * (1 - .55 * a)); pup36(c, gx - 62, 936, 84, t); carrier(c, gx + 24, 934, 74, t, 1, 1); head36(c, P, 1190, 944, .92, -1, 9)
        W_ = [(150, 1330), (330, 1236), (500, 1150), (610, 1072), (672, 1010), (706, 964)]; S = smooth36(W_, 8)
        for i in range(len(S) - 1): v = i / len(S); w_ = lerp(120, 10, v ** .7); line(c, [S[i], S[i + 1]], w_, mix(rgb('0E1A52'), AQ['mid'], .45), .55); 
        for i in range(0, len(S) - 1): v = i / len(S); w_ = lerp(120, 10, v ** .7); y = S[i][1]; line(c, [(S[i][0] - w_ * .5, y + 6 * math.sin(i * 1.3)), (S[i + 1][0] - w_ * .48, S[i + 1][1] + 6 * math.sin(i * 1.3 + 1.3))], lerp(8, 2, v), AQ['edge'], .7)
        F = [(452, 1392), (560, 1300), (590, 1226), (664, 1172), (676, 1116), (720, 1082), (724, 1048), (748, 1026), (748, 1004), (762, 988), (761, 972)]
        for i, (x, y) in enumerate(F[:-1]): v = i / len(F); print29(c, x, y, lerp(118, 12, v ** .62), lerp(.85, .35, v), 1 if i % 2 else -1, dict(dark='0A1238'), 1.5)
        R = random.Random(3); crag36(c, [(780, 1330), (800, 1200), (870, 1130), (970, 1120), (1060, 1180), (1200, 1200), (1200, 1420), (770, 1420)], ((0, 1120, 0, 1420), ((0, rgb('6A63B4')), (.5, rgb('3A3478')), (1, rgb('1C1946')))), R, 7, mink(.8), 11); bow(c, 912, 1180, 150, t, .6, .95)
    vignette(c, .36)
# ---------------- morning ----------------
def s_dawn(c, t, u, d):
    """The door is open."""
    k = ease(u / d)
    with cam(c, lerp(1.0, 1.09, k), 540, 900):
        P = beach36(c, t, 'dawn', 880); sun_(c, 540, 800, 74, t, 1.0); rays(c, 540, 800, t, .09, 16, SUN_L, 1700); oval(c, 540, 1010, 90, 14); fillc(c, 'FFFBE0', .8); r = him(c, 540, 1290, 480, t, hands=((-.24, -.26), (.24, -.26)), mood='happy', look=(0, 0), feet=((-.10, 0), (.10, 0))); [lying36(c, x, y, s_, t, kd, f_, lid=.6, look=(0, 0), hd=.20) for x, y, s_, kd, f_ in ((856, 1336, 290, 1, -1),)]
    rim36(c, '5A3F70', 'D8A0B4'); vignette(c, .20, (.3, .12, .2))
RPX, RPY = 1500, 700
def ranger36(c, t, u, x, spot, s=640):
    """She follows the line with her flashlight. She has all morning."""
    y = 1560; hx, hy = x + 96, 1130; an = math.atan2(spot[1] - hy, spot[0] - hx); L_ = math.hypot(spot[0] - hx, spot[1] - hy); sp = 120; nx, ny = -math.sin(an), math.cos(an); poly(c, [(hx + nx * 16, hy + ny * 16), (spot[0] + nx * sp, spot[1] + ny * sp), (spot[0] - nx * sp, spot[1] - ny * sp), (hx - nx * 16, hy - ny * 16)]); g = cairo.LinearGradient(hx, hy, *spot); g.add_color_stop_rgba(0, 1, .97, .8, .55); g.add_color_stop_rgba(1, 1, .97, .8, .10); c.set_source(g); c.fill(); glow(c, spot[0], spot[1], 210, (1, .97, .8), .85)
    folk26(c, x, y, s, 11, hands=((-.13, .23), ((hx - x) / s, (hy - (y - s * .73)) / s)), shirt='9CA878', pants='4C5A48', hat=lambda c_, a, b, r, l: hathat26(c_, a, b, r, l, '8A6E48'), back=True, facing=1); c.save(); c.translate(hx, hy); c.rotate(an); rr(c, -34, -15, 76, 30, 8); fill_stroke(c, rgb('3A4468'), 9); rr(c, 34, -21, 24, 42, 6); fill_stroke(c, rgb('FFD24A'), 9); c.restore()
def s_ranger(c, t, u, d):
    """Flat, flat, flat."""
    k = ease(u / d); X = lerp(300, 830, k); sx = lerp(520, 1090, k)
    c.save(); c.translate(-X + 300, 0); g = mark36(c, t, RPX, RPY, 1040, 175); [star36(c, x, g(x) + dy, r_, col, a) for x, dy, r_, col, a in ((620, 110, 46, 'FF8A4C', .2), (330, 190, 38, 'B08CFF', .7))]; [((c.new_path(), c.arc(x, g(x) + 60 + 50 * math.sin(x), 11, 0, 7), fill_stroke(c, rgb('F0ECF4'), 5))) for x in range(120, 1300, 74)]; ranger36(c, t, u, lerp(360, 900, k), (sx, g(sx))); c.restore(); rays(c, -80, 380, t, .06, 12, SUN_L, 2200); vignette(c, .24, (.3, .12, .2))
def s_point(c, t, u, d):
    """Up, up, and there he sat."""
    k = ease(ramp(u, .0, .72)); X = lerp(830, 1260, k); sx = lerp(1090, RPX, k); dy = lerp(0, 150, k)
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 760):
        c.save(); c.translate(-X + 300, dy); g = mark36(c, t, RPX, RPY, 1040, 175); [((c.new_path(), c.arc(x, g(x) + 60 + 50 * math.sin(x), 11, 0, 7), fill_stroke(c, rgb('F0ECF4'), 5))) for x in range(1000, 2100, 74) if abs(x - RPX) > 120]; R = random.Random(4); crag36(c, [(RPX - 120, RPY - 26), (RPX + 130, RPY - 34), (RPX + 170, RPY + 10), (RPX + 60, RPY + 40), (RPX - 70, RPY + 34), (RPX - 150, RPY + 6)], ((0, RPY - 40, 0, RPY + 60), ((0, rgb('F4C6C0')), (1, rgb('A87A9C')))), R, 5, INK, 11); star36(c, RPX - 6, RPY + 92, 50, 'FF8A4C', .1); s_ = sit(c, RPX + 6, RPY - 28, 300, t, 0, 0, mood='happy' if u > .8 else 'calm', look=(-.6, .8), blink=blink_(u, 1.1)); ranger36(c, t, u, lerp(900, 1190, k), (sx, g(sx) - 60 * k), 640); c.restore()
    rays(c, -80, 380, t, .06, 12, SUN_L, 2200); vignette(c, .24, (.3, .12, .2))
# ---------------- home ----------------
def inwin(t, awake=0.0): return lambda c_: head(c_, -.185, -.235, .062, mood='calm' if awake else 'tired', blink=0 if awake else 1, halo=True, lw=.008, sun=0.0)
def s_home(c, t, u, d):
    """Far away from everything that is wet."""
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 560, 1000): inland36(c, t); cottage36(c, 540, 1200, 600, t, him=inwin(t)); roadsign36(c, 920, 1330, 176)
    vignette(c, .36)
def s_used(c, t, u, d):
    """He was."""
    q = on(end, 8); k = out_cubic(ramp(u, 0, .55)); y0 = lerp(1560, 1262, k)
    with cam(c, lerp(1.10, 1.0, ease(u / d)), 560, 1000):
        inland36(c, t); cottage36(c, 540, 1200, 600, t, him=inwin(t, 1)); roadsign36(c, 920, 1330, 176, tilt=.05 * math.sin(t * 1.7)); ocean36(c, t, (200, 1330), (226, 1010), 108, 1, (-60, 0), 1.8, ear=.9, look=(1, 0), happy=float(u > q + .5)); lying36(c, 590, 794, 200, t, 1, -1, look=(0, 0), lid=.5); f = sea36(c, t, y0, 420, 26, 300, 12, light=(520, y0)); wg = 34 * math.sin(t * 17); neck36(c, t, [(24, 1360, 70), (14, 1230, 42), (0 + wg, 1130, 25), (-6 + wg * 2, 1070, 12)], seed=2, drip=False); three(c, t, f, ((740, 76, 0, (-1, -.3)), (560, 54, 2, (-.6, -.5))), lid=.3)
    vignette(c, .34)
def s_loop(c, t, u, d):
    """The first picture again, with a lamp in it."""
    k = ease(ramp(u, .1, 1.2))
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 930):
        P = bedroom36(c, t); shine36(c, 806, 690, 560, .34); bed36(c, 640, 1010, 470); him(c, 800, 1012, 486, t, mood='scared', look=(-1, .5) if u < .7 else (0, 0), hands=((-.21, -.08), (.21, -.09)), lean=.06, blink=blink_(u, .62)); f = sea36(c, t, 1236, 742, lerp(110, 150, k), 320, 12, light=(780, 1120)); three(c, t, f, ((292, 74, 0, (1, -.6)), (474, 62, 1, (1, -.7)), (148, 48, 2, (1, -.5))), lid=.30, blink=blink_(u, .9))
    vignette(c, .42)

SHOTS = [(0, s_lock), (hook.at(9) - .07, s_swim), (why.t0 - .08, s_out), (why.at(7) - .07, s_climb), (why.at(13) - .07, s_call), (title.t0 - .34, s_title), (plan.t0 - .10, s_high1), (plan.at(5) - .08, s_high2), (high.t0 - .10, s_boots), (high.at(3) - .06, s_phew), (mid.t0 - .10, s_still), (mid.at(4) - .07, s_up), (out.t0 - .10, s_look), (out.at(4) - .07, s_dry), (out.at(8) - .07, s_stayed), (lean.t0 - .10, s_lean), (lean.at(6) - .07, s_duck), (moon_.t0 - .10, s_follow), (moon_.at(8) - .07, s_sky), (moon_.at(16) - .10, s_found), (touch.t0 - .08, s_ages), (touch.at(11) - .08, s_touch), (light.t0 - .10, s_asleep), (light.at(1) - .10, s_walker), (light.at(8) - .07, s_turns), (go.t0 - .10, s_puppy), (go.at(7) - .10, s_empty), (go.at(13) - .08, s_who), (sun.t0 - .10, s_dawn), (sun.at(1) - .08, s_ranger), (sun.at(10) - .08, s_point), (end.t0 - .10, s_home), (end.at(4) - .10, s_used), (end.t1 + .30, s_loop)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]; [ch.__setitem__('t1', q) for ch in CH for q in STARTS if ch['words'][-1][2] - .02 < q < ch['t1']]
NOCLOCK = {'s_title', 's_home', 's_used', 's_loop'}; GOLDFACE = {'s_dawn', 's_ranger', 's_point'}
NIGHT2 = clock([(0, 1168), (end.t0 - .2, 1160), (TOTAL, 1168)])
def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; u = t - STARTS[i]; SUNNY[0] = 1.0 if nm in GOLDFACE else 0.0
    c.save(); f(c, t, u, STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm in ('s_home', 's_used', 's_loop'): night_clock(c, NIGHT2(t), M0, M1)
    elif nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm in ('s_dawn',) else 0)
    night_tag(c, NIGHT); draw_caption(c, CH, t, CAP_Y); (follow_button(c, t - TOTAL + 1.0) if t > TOTAL - 1.0 else None)
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep36_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
