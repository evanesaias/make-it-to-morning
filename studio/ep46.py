"""Episode 46. A wildfire crosses the only road out, and a gopher tortoise tells it. Everybody runs. "I'm a tortoise." He goes down: fifteen feet of sand, and sand doesn't burn, so they all come to him, the mouse and the snake that eats the mouse, too. "Not tonight." And then there's somebody with a shell of his own, yellow, with wheels, and he is getting out of it. Never get out of your shell. What the man does next is the official advice for a car (stay in it, park where there is nothing to burn, windows up, vents shut, down on the floor under a blanket), and it is exactly what a tortoise does. A hole has no door, so somebody with a light sits down where the door would be, and looks over at the car like he knows how that ends. In the morning the mouse gets a head start, the man comes out of his shell, and he is soft. Everything is black. "I give it two weeks." Salad.
For people who watch twice: the flower in his mouth is gone after "No, no, no", and he has another one in the end. The snake counts to ten with her eyes shut. The sign at the hole says OPEN, then FULL, and in the morning the red ribbon is on it. The plate of the car says NIGHT 46. The last picture is the first one without the fire.
python3 ep46.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots | words"""
import sys
from assets_shell import *
from assets_rattle import owl35
from follow import night_tag, follow_button

NIGHT = 46
PLAN = [('hook', .10, .26), ('road', .14, .32), ('title', .22, .32), ('hole', .14, .30), ('guest', .16, .36), ('him', .16, .34), ('never', .14, .36), ('look', .14, .42), ('right', .14, .36), ('now', .18, .45), ('door', .22, .55), ('light', .20, 1.75), ('sun', .20, .55), ('soft', .16, .50), ('end', .20, 1.95)]
L, TOTAL = timeline('ep46', PLAN); TOTAL = round(TOTAL * 30) / 30; SAY['gopher'] = SAY['goslow'] = rgb('B9E27A'); CH = caption_chunks(L); CH = [ch for ch in recut(CH, {'hook': {3: 2}, 'him': {8: None, 10: None}, 'light': {3: 2, 6: 5, 9: 8}}) if ch['key'] != 'title']
hook, road, title, hole, guest, him, never, look, right, now, door, light, sun, soft_, end = [L[k] for k, _, _ in PLAN]
M0, M1 = 1252, 1862      # 8:52 PM, 7:02 AM: Florida in the middle of April
CLOCK = clock([(0, 1252), (road.t0, 1252), (road.t1, 1253), (title.t1, 1254), (hole.t1, 1255), (guest.t1, 1257), (him.t0, 1258), (him.t1, 1259), (look.t1, 1260), (right.t0, 1260), (right.t1, 1264), (now.t1, 1265), (door.t0 - .121, 1266), (door.t0 - .12, 1271), (door.t1, 1271), (light.t0, 1272), (light.t1 + .45, 1274), (light.t1 + 1.55, 1810), (sun.t0 - .121, 1812), (sun.t0 - .12, 1862), (sun.t1, 1864), (soft_.t0 - .121, 1866), (soft_.t0 - .12, 1884), (soft_.t1, 1886), (end.t0, 1887), (TOTAL, 1890)])
START = {}; _now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def off(l, i): return l.words[i][2] - START[_now[0]]
def cam(c, z, x, y, dx=0, dy=0, rot=0): return Cam(c, z, x, y, dx, dy, rot)
def say_(l, t): return next((.35 + .65 * abs(math.sin((t - w[1]) * 14 + .5)) for w in l.words if w[1] - .02 < t < w[2] + .02), 0.0)
def blinks(u, *ts, d=.11): return 1.0 if any(q < u < q + d for q in ts) else 0.0
def fire_out(c, t, k=1.0, ey=690, ea=190): c.set_source_rgb(*rgb('8E2F34')); c.paint(); lgrad(c, 0, ey - ea, 0, ey, ((0, '4A1C3E'), (1, 'E8602E'))); c.paint(); flames46(c, 540 - ea * 1.4, 540 + ea * 1.4, ey + ea * .22, ea * 1.45 * k, t, 3)
def place46(c, t, **k): return wild46(c, t, 'blaze', **(dict(fh=640, road=None) | k))
# ---------------- everybody runs ----------------
def s_run46(c, t, u, d):
    """One of them does not."""
    sh = 5 * math.sin(t * 37) * math.exp(-u * 1.2)
    with cam(c, lerp(1.04, 1.12, ease(u / d)), 540, 1000, dy=sh):
        P = place46(c, t); [run46(c, k, x + 1500 * (u + o), y, s, t * 17 + o * 9, t, .80, 1, 1, shadow=1) for k, x, y, s, o in (('rabbit', -20, 965, 170, -.26), ('coon', -560, 975, 190, -.08), ('rabbit', -1500, 968, 160, -.1), ('skunk', -2000, 972, 170, -.05))]; owlfly46(c, 300 + 620 * u, 640 - 60 * u, 150, t, .92); dust46(c, 420, 975, 200, t, P, 6, 2)
        tface46(c, 540, 1165, 318, t, lit=.96, rim=1, chew=1, look=(clamp(math.sin(u * 3.6), -1, 1), .2), blink=blinks(u, 1.30))
        [(run46(c, k, x + v * (u + o), y, s, t * 18 + o * 9, t, .96, 1, 1), dust46(c, x + v * (u + o) - s * .4, y, s, t, P, 5, 3)) for k, x, y, s, o, v in (('skunk', 60, 1232, 330, 0, 1050), ('rabbit', -640, 1238, 380, 0, 1250), ('dillo', -1300, 1236, 330, 0, 1150))]; slither46(c, -760 + 1150 * u, 1222, 420, t, .96)
        sparks46(c, t, a=.9)
def s_tort46(c, t, u, d):
    """Obviously."""
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 900): place46(c, t, fh=760, hz=980, pines=((40, 1010, 1300, 1), (1040, 1010, 1240, 3))); tface46(c, 540, 1262, 560, t, lit=1, rim=1, talk=.7 * say_(hook, t), look=(0, 0), lid=.44, blink=blinks(u, d - .42, d=.16)); sparks46(c, t, a=.8)
def s_cross46(c, t, u, d):
    """There was one road."""
    k = ease(ramp(u, .25, on(road, 5) + .10)); sh = 7 * k * math.sin(t * 41); env = lambda x: ramp(abs(x - 540), lerp(330, -40, k), lerp(480, 60, k))
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 900, dy=sh * .5): wild46(c, t, 'blaze', fh=660, env=lambda x: .45 + .55 * env(x), road=(540, 64, 540, 520)); flames46(c, -60, 1140, 990, 520, t, 6, env=lambda x: env(x) * .96); sign46(c, 905, 1120, 250, 'WAY OUT', .05 + .02 * math.sin(t * 9), .95); carback46(c, 540, lerp(1010, 1185, ease(ramp(u, .55, 1.25))), lerp(300, 420, ease(ramp(u, .55, 1.25))), t, .95, ramp(u, .45, .55), .05 * math.sin(t * 20) * ramp(u, .5, .7)); sparks46(c, t)
def s_down46(c, t, u, d):
    """As fast as he can."""
    v = ease(u / d); a = 235; X, Y = 540, 1170
    with cam(c, lerp(1.0, 1.10, v), 540, 1000):
        place46(c, t); q = lerp(0, 1, ramp(u, .0, d)); door46(c, X, Y, a, 'blaze', t, inside=lambda g: tback46(g, X, lerp(Y + 40, Y - 26, q), lerp(200, 118, q), t, t * 7, lerp(.95, .42, q), rim=1 - q, shadow=0)); sign46(c, 905, 1200, 230, 'OPEN', .05, .96); run46(c, 'rabbit', -500 + 1700 * u, 1236, 330, t * 18, t, .96, 1, 1); sparks46(c, t)
def s_title46(c, t, u, d):
    """It gets dark, and cool."""
    v = u / d; in46(c, t, lambda g: fire_out(g, t, 1, 1050, 200), 540, 1050, 200); tface46(c, 540 + 6 * math.sin(t * 5), lerp(1130, 1300, ease(v)), lerp(105, 205, ease(v)), t, lit=lerp(.55, .85, v), bob=.015 * math.sin(t * 9), lid=.42); title_words(c, u, 650)
# ---------------- a hole ----------------
def tunnel46(k):
    P_ = [(596, 700)] + list(TUN46[1:]) + [(300, 1118)]; n = len(P_) - 1; m = clamp(k) * n; i = min(n - 1, int(m)); a, b = P_[i], P_[i + 1]; f = m - i; return lerp(a[0], b[0], f), lerp(a[1], b[1], f), math.atan2(b[1] - a[1], b[0] - a[0])
def s_cut46(c, t, u, d):
    """Fifteen feet, one after the other."""
    k = lerp(.30, .80, u / d); x, y, a = tunnel46(k)
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 460, 900):
        def ins(g): g.save(); g.translate(x, y + 34); g.rotate(a - math.pi); tside46(g, 0, 0, 62, t, t * 9, -1, .92, shadow=0); g.restore()
        cut46(c, t, 'blaze', 1, fh=560, label=ease(ramp(u, .02, on(hole, 1) + .2)), inside=ins, sign='OPEN'); pill(c, '15 FEET', 800, 935, 62, out_back(ramp(u, on(hole, 1) - .02, on(hole, 1) + .18), 1.7), INK, SUN_L)
def s_sand46(c, t, u, d):
    """It has never tried this before."""
    q = on(hole, 5); X = lerp(400, 640, ease(ramp(u, .05, .42))); k = 1 - .97 * ease(ramp(u, q + .05, q + .52)); gone = ramp(u, q + .45, q + .60)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 600, 900):
        sky46(c, t, 'blaze', 760); flames46(c, -140, 420, 1010, 640, t, 5, env=lambda x: ramp(420 - x, 0, 160) * .7 + .3); c.rectangle(-300, 980, 1700, 1200); lgrad(c, 0, 980, 0, 1700, ((0, 'F8BE7C'), (.4, 'D8905A'), (1, '7A3E4C'))); c.fill(); [line(c, [(x, y), (x + 50, y + 4)], 7, rgb('C07A48'), .5) for x, y in ((520, 1060), (700, 1130), (880, 1070), (980, 1160), (620, 1200), (800, 1220))]; [tuft46(c, x, 1000 + 6 * (i % 3), 110, P46('blaze'), i, t, hi=.9) for i, x in enumerate(range(-20, 400, 46))]; flames46(c, -140, 372, 1016, 250, t, 8)
        imp46(c, X, 1110 - 40 * abs(math.sin(u * 14)) * (u < .42), 400, t, (.6, .7) if u < q else (0, .9), ramp(u, q, q + .15), k, 0)
        if gone > 0: [(oval(c, X + 34 * math.sin(i * 2 + u * 3), 1080 - 230 * v, 34 + 90 * v, 28 + 72 * v), fillc(c, 'C9B4C4', .6 * (1 - v))) for i in range(6) for v in [clamp((u - q - .45) * 1.6 - i * .06)] if 0 < v < 1]
def s_all46(c, t, u, d):
    """Word gets around."""
    W0 = (('rabbit', 455, 120), ('mouse', 520, 62), ('coon', 600, 104), ('frog', 660, 70), ('skunk', 395, 92))
    def out(g): fire_out(g, t); [guest46(g, k, x, 700 + s * .6 * (1 - out_back(ramp(u, .10 + .13 * i, .26 + .13 * i), 1.6)), s, t + i, .50, (0, .8), wide=.6) for i, (k, x, s) in enumerate(W0)]
    with cam(c, lerp(1.0, 1.14, ease(u / d)), 540, 760): in46(c, t, out); tback46(c, 540, 1235, 215, t, 0, .82, rim=.9, headup=1, tail=1, rimcol='FF8A34')
# ---------------- the guests ----------------
def desk46(c, t, u, sh=0.0): in46(c, t, lambda g: fire_out(g, t, 1, 560, 150), 560, 560, 150)
def host46(c, t, l, **k): tface46(c, 318, 1212, 262, t, lit=.95, talk=.7 * say_(l, t), **(dict(look=(.8, -.1)) | k))
def slide_(u, a=.0, b=.22, x0=1300, x1=0): return lerp(x0, x1, out_back(ramp(u, a, b), 1.1))
def s_rabbit46(c, t, u, d):
    """One."""
    with cam(c, 1.0 + .03 * u / d, 540, 900): desk46(c, t, u); host46(c, t, guest); guest46(c, 'rabbit', 790 + slide_(u, -.10, .14, 500), 1215, 560, t, .95, (-.6, .4), blinks(u, .34), .2, -1)
def s_owl46(c, t, u, d):
    """Two. He could have flown."""
    with cam(c, 1.0 + .03 * u / d, 540, 900): desk46(c, t, u); host46(c, t, guest); owl35(c, 790 + slide_(u, -.10, .14, 500), 1205, 520, t, turn=-.3, lit=.95, look=(-1, .5), hole=False, wide=.8, bob=abs(math.sin(u * 20)) * (u < .2))
def s_mouse46(c, t, u, d):
    """Three, with room to spare."""
    with cam(c, 1.0 + .03 * u / d, 540, 900): desk46(c, t, u); host46(c, t, guest, look=(.8, .7)); guest46(c, 'mouse', 720 + slide_(u, -.10, .14, 560), 1212, 250, t, .95, (-.5, -.6), 0, 0, 1)
def s_snake46(c, t, u, d):
    """Four. Here it gets quiet."""
    q = on(guest, 8) - .06; e = on(guest, 12); X = 860 + slide_(u, q - .10, q + .30, 520)
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 640, 960): desk46(c, t, u); host46(c, t, guest, look=(.8, lerp(.6, -.6, ramp(u, q, q + .2)))); snake46(c, X, 1214, 560, t, .95, (-.8, .9), 0, clamp(math.sin((u - e) * 13)) * (u > e - .1), 1, 1, -.16); guest46(c, 'mouse', 640 - 40 * ease(ramp(u, q + .1, q + .3)), 1216, 210, t, .95, (.9, -1) if u > q + .1 else (-.4, -.5), 0, .9 * ramp(u, q + .1, q + .2), -1 * (u > q))
def s_not46(c, t, u, d):
    """House rule."""
    with cam(c, lerp(1.10, 1.18, ease(u / d)), 560, 960): desk46(c, t, u); snake46(c, 822, 1214, 560, t, .95, (1, -.9), blinks(u, .62), 0, .6, 1, -.06); host46(c, t, guest, look=(1, -.7), brow=.8, lid=.52, hy=-.10); guest46(c, 'mouse', 566, 1216, 210, t, .95, (.6, -.6), 0, .2, 1)
# ---------------- somebody with a shell ----------------
def s_him46(c, t, u, d):
    """Not from around here."""
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 960): place46(c, t, fh=700); x = 540; car46(c, x, 1100, 640, t, .96, him=dict(mood='scared', look=(math.sin(u * 7), 0)), inside=.5); sparks46(c, t); hole_view46(c, t)
def s_shell46(c, t, u, d):
    """The likeness is hard to miss."""
    q = on(him, 7) - .10
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 900):
        place46(c, t, fh=560); wash(c, (.06, .03, .12), .34); car46(c, 480, 1130, 640, t, .98, him=dict(mood='scared', look=(.4, 0)), legs=ease(ramp(u, q, q + .55)), inside=.5); w = on(him, 11) - .06
        for i, wx in enumerate((.205, .795)):
            k = out_back(ramp(u, w + .10 * i, w + .10 * i + .2), 1.8)
            if k > .02: c.new_path(); c.arc(480 + (wx - .5) * 640, 1130 - .082 * 640, 86 * k, 0, 7); stroke_(c, INK, 20); c.new_path(); c.arc(480 + (wx - .5) * 640, 1130 - .082 * 640, 86 * k, 0, 7); stroke_(c, SUN_L, 10)
def s_out46(c, t, u, d):
    """Oh no."""
    k = out_cubic(ramp(u, .0, .22)); f = ease(ramp(u, .22, .55)); X0, S_ = 420, 1080
    def ht(c_, X, Y): heropack(c_, X(.555) + 40 * f, Y(0), 540, t, feet=((-.02, -.11 + .05 * f), (lerp(.02, .14, f), lerp(-.13, 0, f))), hands=((-.16, -.10), (.20, -.10)), mood='scared', look=(1, -.3), lean=lerp(-.02, .16, f), lit=1)
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 600, 900): place46(c, t, fh=700); car46(c, X0, 1190, S_, t, .96, door=max(.05, k), ht=ht, inside=.6); sparks46(c, t)
def s_no46(c, t, u, d):
    """The fastest he has moved in years."""
    n = sum(ramp(u, on(never, i) - .02, on(never, i) + .05) for i in range(3)); a = .13 * math.sin(n * math.pi) * (1 if int(n) % 2 else -1); v = u - on(never, 0) - .02
    with cam(c, lerp(1.04, 1.12, ease(u / d)), 540, 860):
        place46(c, t, fh=760, hz=980, pines=((40, 1010, 1300, 1), (1040, 1010, 1240, 3))); tface46(c, 540, 1262, 560, t, lit=1, rim=1, talk=.9 * say_(never, t), look=(.3, -.2), lid=0, wide=.9, brow=-.6, tilt=a, stem=0 if v > 0 else 1)
        if v > 0: c.save(); c.translate(640 + 240 * v, 900 - 260 * v + 1500 * v * v); c.rotate(7 * v); stem46(c, 0, 0, 170, 0, t); c.restore()
        sparks46(c, t, a=.8)
def s_never46(c, t, u, d):
    """Like this."""
    q = on(never, 8) - .10; p = ease(ramp(u, q, q + .30))
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 960): place46(c, t); tface46(c, 540, 1190, 420, t, pull=p, lit=1, rim=1, talk=.8 * say_(never, t) * (1 - p), look=(0, 0), lid=.40 if p < .5 else .12, stem=0, blink=blinks(u, d - .22)); sparks46(c, t, a=.8)
# ---------------- a look ----------------
def s_lookf46(c, t, u, d):
    """It is much bigger than he thought."""
    with cam(c, lerp(1.0, 1.09, ease(u / d)), 540, 850): place46(c, t, fh=820, hz=1010, pines=((60, 1040, 1400, 1), (1010, 1040, 1300, 3))); bust(c, 500, 880, 190, t, mood='shock', look=(1, -.6), spark=.8 + .2 * math.sin(t * 17), tilt=.05, shiver=.6, hands=((-1.0, 3.2), (.95, 3.1))); lgrad(c, 1080, 0, 200, 0, ((0, 'FF7A2A', .30), (1, 'FF7A2A', 0))); c.paint(); sparks46(c, t)
def s_lookm46(c, t, u, d):
    """Down there somebody has the answer."""
    p = ease(ramp(u, .34, .62)); lean = ease(ramp(u, 0, .22))
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 480, 980):
        place46(c, t, fh=640); car46(c, 1010, 1085, 860, t, .96, door=0, inside=.5); heropack(c, 640, 1096, 600, t, mood='shock' if u < .55 else 'calm', look=(-.9, 1), lean=-.16 * lean, crouch=.55 * lean, facing=-1, hands=((-.12, .24), (.14, .22)), blink=blinks(u, .74), tilt=-.12 * lean, lit=1)
        tback46(c, 270, 1236 + 16 * p, 236, t, 0, .95, rim=1, headup=1 - p, legs=p < .6); sparks46(c, t, a=.7)
def s_back46(c, t, u, d):
    """He is a quick learner."""
    q = .34; k = 1 - out_cubic(ramp(u, q - .16, q)); sh = 9 * math.exp(-max(0, u - q) * 9) * math.sin(u * 60) * (u > q)
    def ht(c_, X, Y): heropack(c_, X(.53), Y(-.12), 420, t, mood='calm', look=(.2, .6), feet=((0, 0), (.12, .02)), hands=((-.12, .1), (.22, .0)))
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 560, 900, dx=sh): place46(c, t, fh=700); car46(c, 440, 1190, 1080, t, .96, door=k, ht=ht if k > .02 else None, him=dict(mood='calm', look=(.4, .3)) if k <= .02 else None, inside=.6); soundword(c, 'THUNK', 690, 640, 120, PAPER, u - q, .7, 20, -40, .05); sparks46(c, t)
# ---------------- what a tortoise does ----------------
def s_park46(c, t, u, d):
    """The yard in front of his door."""
    k = ramp(u, .0, on(right, 4) + .1)
    with cam(c, lerp(1.10, 1.0, ease(u / d)), 540, 900): yard46(c, t, k, u - on(right, 6) + .02, ramp(u, on(right, 4) - .1, on(right, 4) + .25), 1.0)
def s_win46(c, t, u, d):
    """One."""
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 850): win46(c, t, out_cubic(ramp(u, .06, on(right, 8) + .12)), lambda g: head(g, 520, 840, 176, mood='scared', look=(.7, -.4), tilt=.03 * math.sin(t * 9)), .98)
def s_vent46(c, t, u, d):
    """Two."""
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 850): vent46(c, t, ramp(u, .16, on(right, 10) + .10), .98)
def s_floor46(c, t, u, d):
    """Three, and four."""
    q = on(right, 15) - .05; k = ease(ramp(u, q, q + .55)); h = .5 + .5 * math.sin(t * 9)
    with cam(c, lerp(1.0, 1.12, ease(u / d)), 560, 960): place46(c, t, fh=820, hz=905); cutcar46(c, t, 540, 1165, 1010, k=max(.04, k), haz=clamp(h * 1.6 - .3), peek=lerp(1, .25, k), him=dict(mood='scared', look=(-.2, -.8) if u < q else (.3, .2)), phone_=ramp(u, .15, .35)); sparks46(c, t)
def s_pull46(c, t, u, d):
    """And five. Nobody told him that one."""
    q = on(right, 22) - .10; s = ramp(u, q, q + .62)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 560, 860): place46(c, t, fh=760); car46(c, 380, 1290, 1900, t, .98, him=dict(mood='calm', look=(0, .6), sink=1.32 * ease(s)), inside=.55, haz=clamp(1.3 * math.sin(t * 9)))
def s_proud46(c, t, u, d):
    """He could cry."""
    n = .035 * math.sin(clamp((u - .25) / .5) * math.pi * 2)
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 960): place46(c, t, fh=560); wash(c, (.06, .03, .12), .20); car46(c, 610, 985, 560, t, .98, legs=ease(ramp(u, -.05, .35)), tucked=True, haz=clamp(1.3 * math.sin(t * 9)), inside=.4); door46(c, 380, 1215, 235, 'blaze', t, mound=False, inside=lambda g: tface46(g, 380, 1222, 205, t, lit=.96, rim=.4, look=(.9, -.7), lid=.30, talk=.6 * say_(now, t), stem=0, bob=n, shadow=0))
# ---------------- it is here ----------------
def s_here46(c, t, u, d):
    """Over them, not to them."""
    k = ramp(u, -.10, .55); sh = 11 * ramp(u, .1, .5) * math.sin(t * 43); f = lambda x: .35 + .65 * ramp(x, lerp(1200, -400, k), lerp(1500, -100, k))
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900, dx=sh * .5, dy=sh * .6): cut46(c, t, 'blaze', 1, f, 720, crowd=lambda g: crowd46(g, t, .74, -1, (.5, -1), .5), car=lambda g: car46(g, 846, 742, 390, t, .95, clamp(1.3 * math.sin(t * 9))), sign='FULL'); sparks46(c, t, y1=740, n=60, v=2.0, wind=-260)
CROWD_ = (('rabbit', 196, 1004, 320, (.6, -.7)), ('coon', 330, 1098, 270, (.5, -.7)), ('owl', 900, 1006, 300, (-.6, -.6)), ('skunk', 806, 1092, 262, (-.5, -.7)), ('frog', 236, 1212, 170, (.6, -1)), ('mouse', 700, 1212, 150, (-.3, -1)))
def crowdin46(c, t, lit, mood=-1, wide=.7, back=0.0, blink=0.0, snake=True):
    if snake: snake46(c, 878, 1222, 330, t, lit, (-.6, -.7), blink, 0, .5 if mood > 0 else -.3, 1, -.05)
    for k, x, y, s, lk in CROWD_:
        x += (x - 540) * .05 * back
        if k == 'owl': owl35(c, x, y - 6, s, t, turn=-.4, lit=lit, look=lk, hole=False, wide=wide, blink=blink)
        else: guest46(c, k, x, y, s, t + x, lit, lk, blink, wide, mood)
def s_nodoor46(c, t, u, d):
    """He has never needed one."""
    q = on(door, 8)
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 760, dy=4 * math.sin(t * 39)):
        in46(c, t, lambda g: fire_out(g, t * 1.3, 1.25)); R = random.Random(5); [(glow(c, X, Y, 26, rgb('FF8A2E'), .7 * (1 - v)), oval(c, X, Y, 6, 4), fillc(c, 'FFE29A', 1 - v)) for i in range(22) for v in [(t * R.uniform(.7, 1.3) + R.random()) % 1] for a in [R.uniform(.25, 2.9)] for X, Y in [(540 + math.cos(a) * (120 + 620 * v), 660 + math.sin(a) * (30 + 560 * v))]]
        crowdin46(c, t, .74, -1, .9, 1 * ramp(u, .1, .4)); tface46(c, 520, 1236, 190, t, lit=.84, talk=.7 * say_(door, t), look=(0, -1), lid=.3, stem=0)
# ---------------- the door ----------------
def s_legs46(c, t, u, d):
    """Two bare feet, in all of that."""
    k = lerp(0, .42, ramp(u, .16, on(light, 4) - .05))
    with cam(c, lerp(1.10, 1.24, ease(u / d)), 540, 720): in46(c, t, lambda g: (fire_out(g, t * 1.2, 1.2), sitter46(g, 540, 690, 190, t, k))); crowdin46(c, t, .74, -1, 1.0, 1); tface46(c, 520, 1236, 190, t, lit=.84, look=(0, -1), lid=.10, wide=.3, stem=0)
def s_sit46(c, t, u, d):
    """And then it is dark, and then it isn't."""
    q = on(light, 6); k = lerp(.42, 1.0, ease(ramp(u, .02, q + .12))); w = ease(ramp(u, q + .30, q + .62)); r = 1 - ramp(u, .1, q + .1)
    with cam(c, lerp(1.24, 1.10, ease(u / d)), 540, 720):
        in46(c, t, lambda g: (fire_out(g, t, 1.2), sitter46(g, 540, 690, 190, t, k)), k=max(0, r), warm=w); lit = max(.74 * r, .42, .97 * w)
        if w > .02: lamp46(c, 660, 740, 128, t, w)
        crowdin46(c, t, lit, 1 if w > .4 else 0, .7 * (1 - w), 1 - w); tface46(c, 520, 1236, 190, t, lit=lit, look=(.2, -1), lid=.30, stem=0, blink=blinks(u, q + .8))
def s_warm46(c, t, u, d):
    """It makes no difference who eats whom."""
    b = blinks(u, .5, d=.16)
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 960): in46(c, t, lambda g: (g.set_source_rgb(.03, .03, .08), g.paint()), 200, 520, 150, k=0, warm=1); glow(c, 160, 560, 900, SUN_L, .30); snake46(c, 660, 1226, 640, t, 1, (-.7, .7), b, 0, 1, 1, -.10); c.save(); guest46(c, 'mouse', 400, 1222, 300, t, 1, (-.6, -.5), blinks(u, .3), 0, 1, tilt=.12); c.restore()
def s_over46(c, t, u, d):
    """The whole forest burns, and he looks at a car."""
    tr = ease(ramp(u, on(light, 13) - .05, on(light, 14) + .10))
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 460, 980): place46(c, t, fh=860, hz=900); door46(c, 320, 1190, 205, 'blaze', t, fill=(.30, .18, .10), glow_=.6); sign46(c, 128, 1228, 180, 'FULL', -.06, .96); keeper46(c, 320, 1200, 268, t, tr); car46(c, 820, 1196, 470, t, .98, clamp(1.3 * math.sin(t * 9))); sparks46(c, t)
def s_knows46(c, t, u, d):
    """He nods, once."""
    n = math.sin(clamp((u - .45) / .45) * math.pi); K, G = (.035, .04, .10), rgb('FFD890')
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 640, 900):
        place46(c, t, fh=860, hz=900); car46(c, 730, 1110, 640, t, .98, clamp(1.3 * math.sin(t * 9)), blanket=1 + .10 * math.sin(t * 2), inside=.45); sparks46(c, t, a=.7)
        def sh(*q): path(c, *q); c.set_source_rgb(*K); c.fill_preserve(); c.set_source_rgba(*G, .9); c.set_line_width(12); c.stroke()
        glow(c, 60, 1050, 620, rgb('FFC04A'), .55); sh(('M', -260, 2000), ('C', -240, 1420, -120, 1180, 120, 1150), ('C', 330, 1170, 440, 1420, 450, 2000), 'Z'); c.new_path(); c.arc(150 + 10 * n, 940 + 26 * n, 176, 0, 7); c.set_source_rgb(*K); c.fill_preserve(); c.set_source_rgba(*G, .9); c.set_line_width(12); c.stroke(); c.new_path(); c.arc(150 + 10 * n, 940 + 26 * n, 160, -1.3, 1.3); stroke_(c, 'FF8A3A', 20, .85); sh(('M', -90, 1180), ('C', -40, 1060, 80, 1080, 130, 1098), ('C', 220, 1070, 330, 1080, 372, 1200), ('C', 220, 1250, 40, 1250, -90, 1180), 'Z')
def s_sleep46(c, t, u, d):
    """Fire never stays."""
    k = 1 - ease(ramp(u, .0, .40)); z = lerp(1.0, 1.42, ease(ramp(u, .15, d)))
    with view(c, z, lerp(540, 400, ease(ramp(u, .15, d))), lerp(960, 960, u / d), 540, lerp(960, 900, u / d)):
        cut46(c, t, 'blaze' if u < .16 else 'embers', k, None, 620, lamp=1, crowd=lambda g: crowd46(g, t * .5, 1, 1, (0, 0), 0, 1, sleepy=True), car=lambda g: car46(g, 866, 742, 400, t, .72, inside=0), door=lambda g: (keeper46(g, 596, 742, 86, t, 0, glow_=.8)), sign='FULL')
        [soundword(c, 'z', 300 + 60 * i, 990 - 12 * i, 44, PAPER, (u * 1.2 + i * .42) % 1.3, 1.25, 26, -60) for i in range(3)]
# ---------------- morning ----------------
def burnt46(c, t, k=0.0, hz=900, pines=PINES46, wisps=True, sun=True, road=None):
    P = wild46(c, t, 'dawn', hz, 0, road=road, pines=pines, tuft=False, behind=lambda g: sun_(g, 250, hz - 70, 66, t) if sun else None); R = random.Random(12)
    [(oval(c, R.uniform(-40, 1120), hz + 30 + 760 * R.random() ** 1.4, R.uniform(16, 60), R.uniform(4, 10)), fillc(c, 'B8AFC4', .30)) for _ in range(34)]; [(line(c, [(x, y), (x + dx, y - h)], w, rgb('14101E')), line(c, [(x + w * .2, y), (x + dx + w * .2, y - h)], w * .2, rgb('8A7E98'), .5)) for x, y, dx, h, w in ((70, 1010, 16, 90, 20), (1010, 1040, -20, 120, 24), (420, 950, 8, 50, 12), (700, 960, -8, 44, 11))]
    if wisps: [wisp46(c, x, y, s, t, i, .42) for i, (x, y, s) in enumerate(((90, 930, 420), (985, 930, 520), (640, 940, 300)))]
    return P
def prints46(c, x, y, x1, y1, n=9, s=40, a=.8):
    """Somebody has left, barefoot."""
    r = math.atan2(x1 - x, y - y1); [barefoot41(c, lerp(x, x1, i / n) + (14 if i % 2 else -14) * (1 - .4 * i / n), lerp(y, y1, i / n), s * (1 - .5 * i / n), r, a, '100C1A', 1 if i % 2 else -1) for i in range(n)]
def s_sun46(c, t, u, d):
    """The door has gone home."""
    SUNNY[0] = 1.0
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 960): burnt46(c, t); rays(c, 250, 830, t, .05, 16); door46(c, 560, 1180, 215, 'dawn', t, grass=False, glow_=.35); prints46(c, 620, 1236, 980, 1010, 8, 62); sign46(c, 262, 1210, 230, 'FULL', -.06, 1, 1.0, t, burnt=.4)
def s_mouse2_46(c, t, u, d):
    """Fair is fair."""
    q = on(sun, 2) - .10; x = lerp(470, -300, ramp(u, q, q + .95) ** 1.3); n = int(max(0, (u - q)) / .30) + 1
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 1000):
        burnt46(c, t, sun=False); X, Y, a = 680, 1190, 262
        def ins(g): snake46(g, 838, 1200, 168, t, .95, (0, 0), 1, 0, 1, 1, .0); tface46(g, 612, 1202, 160, t, lit=.95, look=(-1, .1), lid=.36, stem=0, shadow=0, talk=.6 * say_(sun, t))
        door46(c, X, Y, a, 'dawn', t, inside=ins, grass=False, glow_=.55); sign46(c, 330, 1030, 200, 'FULL', -.06, 1, 1.0, t, burnt=.4); run46(c, 'mouse', x, 1216, 230, t * 26, t, 1, -1); [line(c, [(x + 150 + 40 * i, 1130 + 26 * i), (x + 260 + 50 * i, 1130 + 26 * i)], 9, PAPER, .5) for i in range(3)] if u > q else None
        if u > q: pill(c, str(min(10, n)), 868, 850, 70, .85 + .15 * math.exp(-((u - q) % .30) * 14), INK, SUN_L)
def s_comes46(c, t, u, d):
    """One leg, then the other one."""
    SUNNY[0] = 1.0; k = out_cubic(ramp(u, .0, .25)); f = ease(ramp(u, .25, .85)); st = ramp(u, 1.0, 1.4)
    def ht(c_, X, Y): heropack(c_, X(.555) + 120 * f, Y(.02 * f), 540, t, feet=((-.08 * f, -.11 * (1 - f)), (.10, 0)), hands=((-.16, lerp(.10, -.30, st)), (.18, lerp(-.02, -.32, st))), mood='tired' if st < .5 else 'happy', look=(.4, -.2), lean=.10 * (1 - f))
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 600, 900): burnt46(c, t, sun=False); car46(c, 400, 1190, 1080, t, 1.0, door=max(.02, k), inside=.1); 
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 600, 900): ht(c, lambda v: 400 + (v - .5) * 1080, lambda v: 1190 + v * 1080)
def s_soft46(c, t, u, d):
    """He has to be sure."""
    SUNNY[0] = 1.0; q = on(soft_, 9) - .16; p = ramp(u, q, q + .10) * (1 - ramp(u, q + .14, q + .34)); w = math.exp(-max(0, u - q - .14) * 7) * math.sin(max(0, u - q - .14) * 34) * (u > q + .14); n = ease(ramp(u, .05, q - .08))
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 560, 1000):
        burnt46(c, t); c.save(); c.translate(760, 1222); c.scale(1 - .16 * p + .05 * w, 1 + .09 * p - .04 * w); c.translate(-760, -1222); sit(c, 760, 1222, 560, t, hug=0, mood='calm' if u < q else 'shock' if p > .3 else 'happy', look=(-1, .7), blink=blinks(u, .3)); c.restore()
        tside46(c, lerp(232, 292, n) + 40 * p, 1226, 220, t, u * 5 * (u < q - .1), 1, 1, look=.8, neck=.9 * n, lid=.36, talk=.7 * say_(soft_, t), stem=0)
def s_black46(c, t, u, d):
    """As far as one can see."""
    SUNNY[0] = 1.0
    with cam(c, lerp(1.12, 1.0, ease(u / d)), 540, 1000): burnt46(c, t, hz=820, pines=((-30, 850, 1100, 1), (150, 825, 820, 2), (965, 830, 880, 3), (1120, 860, 1160, 4), (820, 818, 660, 5), (300, 816, 640, 6), (560, 812, 480, 2), (690, 814, 520, 1))); car46(c, 300, 1130, 260, t, 1); heropack(c, 560, 1160, 210, t, mood='sad', look=(.4, -.2)); tside46(c, 700, 1168, 62, t, 0, -1, 1, stem=0)
def s_sad46(c, t, u, d):
    """He takes it personally."""
    SUNNY[0] = 1.0
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 500, 900): burnt46(c, t); bust(c, 420, 850, 180, t, mood='sad', look=(.5, .5), tilt=.08, hands=((-1.0, 3.2), (1.0, 3.2))); tface46(c, 810, 1232, 170, t, lit=1, look=(-.8, -.8), lid=.46, stem=0, talk=.7 * say_(end, t))
def s_two46(c, t, u, d):
    """Fourteen mornings."""
    q = on(end, 9) - .06; w = ramp(u, .10, d - .04); day = 1 + int(13.99 * w); f = (w * 14) % 1; nt = clamp(1.6 * math.sin(math.pi * (f * 2 - .5)) - .35) if w < .96 else 0; SUNNY[0] = 1 - nt
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 960):
        burnt46(c, t, sun=False, wisps=w < .2)
        if w > .35: c.push_group(); wild46(c, t, 'green', fire=0, road=None, tuft=True); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(ease(ramp(w, .35, 1)))
        a = math.pi * (1.15 - 1.3 * f); (sun_(c, 540 + 560 * math.cos(a), 900 - 520 * math.sin(a), 58, t) if math.sin(a) > -.05 else None); shoots46(c, t, w); wash(c, (.03, .04, .16), .52 * nt); sit(c, 780, 1222, 420, t, mood='sad' if w < .4 else 'calm' if w < .8 else 'happy', look=(-.3, .3)); tface46(c, 330, 1226, 200, t, lit=1 - .3 * nt, look=(.2, .1), lid=.46, stem=0, blink=1 if nt > .5 else 0)
    pill(c, f'DAY {day}', 540, 214, 74, 1, INK, SUN_L)
def s_salad46(c, t, u, d):
    """There it is."""
    SUNNY[0] = 1.0; q = on(end, 11); e = out_back(ramp(u, q - .30, q - .08), 1.5)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 1000):
        wild46(c, t, 'green', fire=0, road=None); shoots46(c, t, 1, n=300, s=1.2, keep=(250, 830, 1000, 1260)); ch = .5 + .5 * math.sin(t * 9.5); sit(c, 912, 1060, 300, t, cross=True, hug=0, mood='happy' if u < q + .4 else 'calm', look=(-.6, .3), talk=.45 * ch if u > q + .5 else 0); bowl46(c, 912, 1052, 160, t)
        tface46(c, 540, 1165, 318, t, lit=1, chew=1 if u > q + .35 else 0, talk=.8 * say_(end, t), look=(0, 0), lid=.40, stem=max(.02, e), blink=blinks(u, q + .9)); guest46(c, 'rabbit', 150, 1010, 190, t, 1, (.8, .3), mood=1); guest46(c, 'mouse', 222, 1030, 84, t, 1, (.8, .3), mood=1)
SHOTS = [(0, s_run46), (hook.at(5) - .08, s_tort46), (road.t0 - .10, s_cross46), (road.at(7) - .10, s_down46), (title.t0 - .22, s_title46),
         (hole.t0 - .10, s_cut46), (hole.at(4) - .10, s_sand46), (hole.at(7) - .08, s_all46), (guest.t0 - .12, s_rabbit46), (guest.at(2) - .10, s_owl46), (guest.at(4) - .10, s_mouse46), (guest.at(6) - .06, s_snake46), (guest.at(13) - .12, s_not46),
         (him.t0 - .10, s_him46), (him.at(4) - .10, s_shell46), (him.at(12) - .12, s_out46), (never.t0 - .10, s_no46), (never.at(3) - .10, s_never46), (look.t0 - .10, s_lookf46), (look.at(5) - .08, s_lookm46), (look.at(9) - .22, s_back46),
         (right.t0 - .10, s_park46), (right.at(7) - .10, s_win46), (right.at(9) - .10, s_vent46), (right.at(11) - .10, s_floor46), (right.at(18) - .12, s_pull46), (now.t0 - .14, s_proud46),
         (door.t0 - .20, s_here46), (door.at(3) - .10, s_nodoor46), (light.t0 - .12, s_legs46), (light.at(5) - .10, s_sit46), (light.at(9) + .10, s_warm46), (light.at(12) - .12, s_over46), (light.at(19) - .12, s_knows46), (light.t1 + .42, s_sleep46),
         (sun.t0 - .12, s_sun46), (sun.at(1) - .12, s_mouse2_46), (soft_.t0 - .12, s_comes46), (soft_.at(7) - .12, s_soft46), (end.t0 - .12, s_black46), (end.at(2) - .10, s_sad46), (end.at(6) - .10, s_two46), (end.at(11) - .42, s_salad46)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]; [ch.__setitem__('t1', q) for ch in CH for q in STARTS if ch['words'][-1][2] - .02 < q < ch['t1']]
NOCLOCK = {'s_title46', 's_two46', 's_salad46'}
def draw(c, t):
    c.set_source_rgb(*rgb('2A1530')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; u = t - STARTS[i]; SUNNY[0] = 0.0
    c.save(); f(c, t, u, STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm == 's_sun46' else 0)
    night_tag(c, NIGHT); draw_caption(c, CH, t, CAP_Y); (c.save(), c.translate(0, 60), follow_button(c, t - TOTAL + 1.0), c.restore()) if t > TOTAL - 1.0 else None
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep46_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
