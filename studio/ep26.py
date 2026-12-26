"""Episode 26, a true story: power poles fall on 34 cars, and for five hours nobody gets out. At sunrise all the cars are empty, because everybody is at home.
What is made up is drawn with a pencil in front of the viewer: car number 35 and the light. Everything else is in facts_ep26.md.
python3 ep26.py sheet 0.. | at out.jpg 1.2 3 | render out.mp4 a b | shots"""
import sys
from assets_poles import *
from assets_cave import soundword
from assets_flood import _sm

PLAN = [('hook', .10, .10), ('true', .05, .22), ('made', .05, .34), ('title', .05, .36), ('inch', .05, .26), ('dead', .05, .30), ('cold', .05, .34), ('rule', .05, .26), ('hours', .05, .40), ('light', .05, .50), ('sun', .05, .62), ('why', .05, .34), ('end', .05, 1.22)]
L, TOTAL = timeline('ep26', PLAN); TOTAL = round(TOTAL * 30) / 30; CH = caption_chunks(L); hook, true, made, title, inch, dead, cold, rule, hours, light, sun, why, end = [L[k] for k, _, _ in PLAN]
CH = [ch for ch in CH if ch['key'] != 'title']; SAY['ask'] = SAY['narrator']
for ch in CH:
    if ch['key'] == 'true' and ch['t0'] >= true.at(11) - .05: ch['col'] = EMBER
OFF3 = (why.at(2) + .34, why.at(4) + .20, why.at(8) + .06)      # the three switches
PER = .70      # one blink of the hazard lights, and one beat of the music
M0, M1 = 1018, 1813      # 4:58 PM; 6:13 AM, sunrise in Westminster, Maryland, on Aug 8, 2023
CLOCK = clock([(0, 1018), (title.t1, 1019), (inch.t0, 1026), (dead.t1, 1028), (cold.t0, 1041), (cold.t1, 1042), (rule.t0, 1046), (rule.t1, 1050), (hours.t0 - .09, 1051), (hours.t0 - .05, 1080), (hours.at(2) - .10, 1081), (hours.at(2) - .06, 1140), (hours.at(3) - .10, 1141), (hours.at(3) - .06, 1200), (hours.at(4) - .10, 1201), (hours.at(4) - .06, 1212), (hours.at(12) - .10, 1213), (hours.at(12) - .06, 1262), (light.t0, 1263), (light.t1 + .40, 1272), (sun.t0 - .10, 1272.5), (sun.t0 - .06, 1813), (TOTAL, 1815)])
FALL = [2.42, 2.20, 1.52, 1.26, 1.02, .80] + [-9] * 11; HIT = [f + .52 for f in FALL]
_now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def at_(x): return x - START[_now[0]]
def blink(t): return 1 if (t / PER) % 1 < .5 else .04
def inside35(c, x, y, r): head(c, x, y, r, 'scared', look=(.5, -.3), lw=.0075, halo=False)
def ck(t, a=1.0): return lambda P, w: chalk26(c_[0], P, w * 1.05, CHALK, t, a, 1.6)
c_ = [None]
# ---------------- 4:58 PM ----------------
DOM = [-.36, -.05, .50, 1.02, 1.42]
def s_domino(c, t, u, d):
    """The whole danger is in the first picture: they are big, they come this way, and he sits under the last one."""
    j = sum(math.exp(-(t - q - .54) * 10) * 12 for q in DOM if t > q + .54); fl = max(0, 1 - abs(t - .02) / .10) + .7 * max(0, 1 - abs(t - .90) / .12)
    with Cam(c, lerp(1.0, 1.06, u / d), 560, 900, dx=j * math.sin(t * 83), dy=j * math.cos(t * 71)): domino26(c, t, DOM, lambda c, x, y, r: head(c, x, y - .004, r * 1.08, 'shock', look=(-.5, -1.1), lw=.0085, halo=False), shelf=lerp(330, 470, u / d), light=clamp(fl)); srain26(c, t, .55)
    vignette(c, .34)
def s_fall(c, t, u, d):
    """And from the road."""
    v = View26(z=lerp(0, 1.5, ease(u / d))); j = sum(math.exp(-(t - h) * 9) * (12 - 1.4 * i) for i, h in enumerate(HIT[:7]) if t > h) * 1.2; fl = max(0, 1 - abs(t - .02) / .10) + .8 * max(0, 1 - abs(t - 2.06) / .12)
    with Cam(c, 1.03, 540, 800, dx=j * math.sin(t * 83), dy=j * math.cos(t * 71)):
        highway26(c, t, v, 'storm', FALL, shelf=lerp(470, 640, ease(u / d)), light=clamp(fl), own=(4.35 + v.z, lambda: ownback26(c, v, t, haz=blink(t), z=4.35 + v.z, hop=9 * max(0, math.sin((t - HIT[1]) * 22)) * math.exp(-(t - HIT[1]) * 6) if t > HIT[1] else 0)), per=PER)
        for i, h in enumerate(HIT):
            if 0 < t - h < .16 and h > .3 and POLES[i] > v.z + 2: X, Y = v.p(-2.0, 1.8, POLES[i]); spark26(c, X, Y, 1.7 * v.m(POLES[i]) ** .85, int(t * 30) + i)
        srain26(c, t, .62)
    vignette(c, .34)
def s_stuck(c, t, u, d):
    """He looks up. Something comes down, and stops."""
    b = d * .52; k = out_cubic(ramp(u, b - .12, b)); sh = math.exp(-max(0, u - b) * 8) * (u > b); w = u - b
    with Cam(c, lerp(1.0, 1.05, u / d), 460, 780, dx=16 * sh * math.sin(u * 70), dy=12 * sh * math.cos(u * 64)):
        window26(c, t, lambda c: bust(c, 400, 800 + 26 * sh, 190, t, mood='scared' if u < b else 'shock', look=(.5, -1.1) if u < b else (1.1, -.1), halo=False), lit=lerp(.86, .42, math.sin(math.pi * clamp(u / b))) if u < b else .86); y = lerp(-300, 720, k) + 46 * sh * math.sin(w * 26)
        if u > b - .12: loosewire26(c, 760 + 70 * sh * math.sin(w * 17), y, t, .25)
    vignette(c, .36)
def s_real(c, t, u, d):
    """A press photo, and a stamp."""
    c.set_source_rgb(*rgb('E9E2D2')); c.paint(); R = random.Random(3); [(oval(c, R.uniform(0, W), R.uniform(0, H), R.uniform(60, 220), R.uniform(30, 120)), fillc(c, 'D9CFBA', .35)) for _ in range(14)]; b = on(true, 2) - .06
    with Cam(c, lerp(1.0, 1.05, u / d) + (.03 * math.exp(-(u - b) * 14) if u > b else 0), 540, 800, rot=-.012):
        c.save(); rr(c, 86, 372, 908, 860, 10); fill_stroke(c, PAPER, 10, INK); c.rectangle(122, 408, 836, 680); c.clip(); c.translate(540 - 540 * .86, 408 - 330 * .86); c.scale(.86, .86); v = View26(z=1.5); highway26(c, 3.4, v, 'storm', None, shelf=600, haz=0, per=PER); c.restore(); c.save(); c.rectangle(122, 408, 836, 680); c.clip(); wash(c, (.92, .84, .66), .20); c.restore(); c.rectangle(122, 408, 836, 680); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        q = on(true, 3) - .08; n = clamp((u - q) / .5); s = 'WESTMINSTER, MARYLAND'; text(c, s[:int(len(s) * n)], 128, 1152, 66, INK, align='l') if n > 0 else None; q2 = on(true, 4) - .06; s = 'AUGUST 7, 2023'; n = clamp((u - q2) / .4); text(c, s[:int(len(s) * n)], 128, 1212, 56, rgb('B8483A'), align='l') if n > 0 else None
        stamp26(c, 600, 610, u - b, .98)
    vignette(c, .14)
ORD = list(range(34)); random.Random(8).shuffle(ORD)
def s_count(c, t, u, d):
    """One, two, three, ... thirty-four."""
    a, b = .02, on(true, 6) + .16; n = clamp((u - a) / (b - a)) ** .8 * 34; T = lambda i: a + (b - a) * ((i + 1) / 34) ** (1 / .8)
    with Cam(c, lerp(1.14, 1.0, ease(u / d)), 540, 900): above26(c, t, 'storm', n, blink(t), pop=lambda i: u - T(i), order=ORD, wires=ramp(u, b, b + .2), poles=u > on(true, 7) - .05)
    srain26(c, t, .4); z = 1 + .16 * math.exp(-((u * 30) % 3) * .8) * (n < 34) + (.22 * math.exp(-(u - b) * 9) if u > b else 0)
    with Cam(c, z, 540, 640): text(c, str(int(n)), 540, 740, 330, PAPER if n < 34 else SUN, stroke=36)
    vignette(c, .36)
def s_nobody(c, t, u, d):
    with Cam(c, lerp(1.35, 1.85, ease(u / d)), 660, 1000): above26(c, t, 'storm', 34, blink(t))
    srain26(c, t, .4); wash(c, (.02, .03, .10), .30 * ease(u / d)); vignette(c, .62)
def outline35():
    x, y = slotxy26(*GAP26); q = 84; return [rrpts26(x - 40, y - 92, 80, 184, 16), [(x - 35, y - 37), (x + 35, y - 37), (x + 29, y - 13), (x - 29, y - 13), (x - 35, y - 37)], [(x - 29, y + 54), (x + 29, y + 54), (x + 34, y + 70), (x - 34, y + 70), (x - 29, y + 54)]]
def car35(c, t, k=1.0, lit=.95):
    x, y = slotxy26(*GAP26)
    if k > .02: c.save(); c.rectangle(x - 60, y - 100, 120, 200 * k); c.clip(); top26(c, x, y, 186, .012 * math.sin(int(t * 8) * 2.1), 'F4C22E', 'hatch', lit, 0, num='35'); c.restore()
def s_pencil(c, t, u, d):
    """The only place where we have drawn something in."""
    x, y = slotxy26(*GAP26); a, b = .30, on(made, 6) + .10; k = ease(ramp(u, a, b)); f = ramp(u, b + .02, b + .34); z = lerp(1.5, 2.9, ease(ramp(u, 0, .7)))
    with Cam(c, z, x, y, dx=lerp(0, 540 - x, ease(ramp(u, 0, .7))), dy=lerp(0, 800 - y, ease(ramp(u, 0, .7)))):
        above26(c, t, 'storm', 34, blink(t)); wash(c, (.02, .03, .10), .22); car35(c, t, f); p = strokes26(c, outline35(), max(.004, k), 6, CHALK, t, 1 - .5 * f, amp=1.2) if u > a - .02 else (x, y)
        if f > 0 and f < 1: p = (x + 40 * math.sin(u * 60), y - 92 + 184 * f)
        o = 1 - out_cubic(ramp(u, .04, a)); g = ease(ramp(u, b + .36, b + .6)); pencil26(c, p[0] + 260 * o + 330 * g, p[1] - 300 * o - 300 * g, 300, -.80 + .05 * math.sin(u * 40) * (0 < k < 1))
    vignette(c, .44)
def s_you(c, t, u, d):
    x, y = slotxy26(*GAP26); q = out_back(ramp(u, .02, .22), 1.8)
    with Cam(c, lerp(2.9, 3.2, u / d), x, y, dx=540 - x, dy=800 - y): above26(c, t, 'storm', 34, blink(t)); wash(c, (.02, .03, .10), .22); car35(c, t)
    S = [(190, 500), (250, 540), (330, 640), (400, 720)]
    if q > .03: chalk26(c, S[:max(2, int(4 * clamp(q)))], 20, SUN_L, t); chalk26(c, [(330, 726), (402, 722), (392, 650)], 20, SUN_L, t, seed=4) if q > .8 else None; c.save(); c.translate(220, 440); c.rotate(-.08); text(c, 'YOU', 0, 0, 190 * q, SUN_L, stroke=22); c.restore()
    vignette(c, .44)
def s_lamp(c, t, u, d):
    """And one small thing next to the road. It lights up by itself."""
    a, b = .10, on(made, 13) + .06; k = ease(ramp(u, a, b)); x, y = 540, 760; field26(c, t, 0, wires=False); wash(c, (.02, .03, .10), .18); lit = ramp(u, b + .03, b + .12); S = [[(x - 74, y - 40), (x - 74, y + 120), (x + 74, y + 120), (x + 74, y - 40), (x - 74, y - 40)], [(x - 92, y + 120), (x + 92, y + 120), (x + 92, y + 158), (x - 92, y + 158), (x - 92, y + 120)], [(x + 70 * math.cos(q), y - 52 - 86 * math.sin(q)) for q in [math.pi * i / 10 for i in range(11)]]]
    if lit > 0: far_light(c, x, y + 44, 3.2, t, lit)
    p = strokes26(c, S, max(.004, k), 13, CHALK, t, amp=2.4) if u > a else (x, y); g = ease(ramp(u, b + .12, b + .30)); o = 1 - out_cubic(ramp(u, 0, a)); pencil26(c, p[0] + 420 * o + 130 * g, p[1] - 420 * o - 130 * g, 860, -.80 + .04 * math.sin(u * 40) * (k < 1)); vignette(c, .44)
def s_title(c, t, u, d):
    v = View26(z=1.5 + .5 * u); highway26(c, t, v, 'storm', None, shelf=620, haz=1, per=PER, own=(5.85 + .5 * u, lambda: ownback26(c, v, t, haz=blink(t), z=5.85 + .5 * u))); srain26(c, t, .5); wash(c, (.02, .02, .10), .42); title_words(c, u - .05, 740) if u > .05 else None; vignette(c, .44)
# ---------------- one inch ----------------
def s_inch(c, t, u, d):
    e = ease(u / d)
    with Cam(c, lerp(1.0, 1.10, e), 560, 780):
        window26(c, t, lambda c: bust(c, 400, 800, 190, t, mood='scared', look=(1.1 + .12 * math.sin(t * 2.0), 0), halo=False, blink=1 if 1.0 < u < 1.09 else 0)); x, y = loosewire26(c, 760, 700, t, .5); inch26(c, 672, 862, ramp(u, on(inch, 3) - .08, on(inch, 3) + .14), t)
    vignette(c, .40)
def s_spark(c, t, u, d):
    """Copper, rain, nothing."""
    bsky26(c, 'storm', 1100); wash(c, (.03, .05, .12), .30)
    with Cam(c, lerp(4.6, 5.0, u / d), 540, 760, dy=-60): x, y = loosewire26(c, 540, 720, t, .30, 34, 1.0, top=(620, -80)); v = clamp((u - .30) / .7); (c.new_path(), c.arc(x, y + 8 + 220 * v * v, 5.5, 0, 2 * math.pi), fill_stroke(c, rgb('A8E6FF'), 1.8, INK)) if u > .30 else None
    srain26(c, t, .35); vignette(c, .5)
def s_hum(c, t, u, d):
    """He listens."""
    q = ease(ramp(u, 0, .25))
    with Cam(c, lerp(1.10, 1.16, u / d), 520, 780): window26(c, t, lambda c: bust(c, lerp(400, 470, q), 800, 190, t, hands=((-1.0, 3.2), (lerp(1.0, 1.16, q), lerp(3.2, .22, q))), bends=(1, 1), mood='calm', look=(1.0, -.3), tilt=.20 * q, halo=False)); loosewire26(c, 790, 660, t, .3)
    vignette(c, .40)
def s_dead(c, t, u, d):
    """So he reaches for the handle."""
    q = ease(ramp(u, .15, d - .05))
    with Cam(c, lerp(1.06, 1.0, u / d), 520, 800): window26(c, t, lambda c: bust(c, 420, 800, 190, t, hands=((-1.0, 3.2), (lerp(1.2, 1.55, q), lerp(2.2, 1.34, q))), mood='smug', look=(1.0, .5), halo=False)); loosewire26(c, 790, 660, t, .4)
    vignette(c, .40)
def s_driver(c, t, u, d):
    """Somebody else, a few cars further on."""
    lit = .86; c.set_source_rgb(*mt('35404F', lit)); c.paint(); bsky26(c, 'storm', 720); shelf26(c, t, 460); [(oval(c, -40 + 96 * i, 700, 74, 60), fillc(c, mix(rgb(P26['storm']['tree']), rgb('EBCB74'), .10))) for i in range(13)]; c.rectangle(-300, 700, W + 600, 400); fillc(c, '4A5464'); srain26(c, t, .5)
    path(c, ('M', -300, -300), ('L', W + 300, -300), ('L', W + 300, 2300), ('L', -300, 2300), 'Z'); c.new_sub_path(); rr(c, 60, 360, 960, 700, 90); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgb(*mt('4A566C', lit)); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING); rr(c, 60, 360, 960, 700, 90); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke(); k = ease(ramp(u, .2, .5)); tap = 14 * max(0, math.sin((u - .7) * 22)) * (u > .7)
    with Cam(c, lerp(1.0, 1.06, u / d), 540, 860):
        rrect_(c, 250, 700, 420, 900, 120, mt('66546A', lit), 22, INK); x, y, r = 460, 830, 190; path(c, ('M', x - 330, 2100), ('C', x - 330, 1240, x - 200, 1090, x, 1060), ('C', x + 200, 1090, x + 330, 1240, x + 330, 2100), 'Z'); fill_stroke(c, mt('8C4A3E', lit), 22, INK); [line(c, [(x + d_, 1110), (x + d_ * 1.1, 2100)], 10, INK, .25) for d_ in (-190, -90, 90, 190)]; [line(c, [(x - 300, yy), (x + 300, yy)], 10, INK, .25) for yy in (1240, 1360, 1480)]; face26(c, x, y, r, 36, mood='worry', look=(.9, .8 * k), lit=lit); rrect_(c, x + 236, 930, 340, 190, 30, rgb('0A0E18'), 20, INK); glow(c, x + 406, 1020, 340, rgb('FFB04A'), .55); text(c, '84°F', x + 406, 1058, 100, rgb('FFB04A')); arm3(c, (x + 240, 1330), (x + 400, 1420), (lerp(x + 330, x + 420, k), lerp(1500, 1176, k) - tap), 180, mt('8C4A3E', lit), mt(SKIN[random.Random(36 * 977 + 5).randrange(6)], lit))
    vignette(c, .42)
def s_minus(c, t, u, d):
    f = on(cold, 8) - .08; j = 10 * math.exp(-(u - f) * 7) if u > f else 0
    with Cam(c, lerp(1.0, 1.12, ease(u / d)), 540, 860, dx=j * math.sin(u * 80)): dash26(c, t, u, f)
    vignette(c, .46)
def s_august(c, t, u, d):
    """In August."""
    q = out_back(ramp(u, .06, .30), 1.5); x = lerp(1300, 850, q)
    with Cam(c, lerp(1.16, 1.24, u / d), 540, 900): dash26(c, t, 9, 0); rrect_(c, x - 84, 1210, 168, 120, 26, rgb('1B202C'), 15, INK); icepop26(c, x, 1090, 250, t, .97)
    vignette(c, .36)
# ---------------- stay ----------------
def s_alive(c, t, u, d):
    k = ease(ramp(u, .02, .45))
    with Cam(c, lerp(1.0, 1.05, u / d), 540, 900): current26(c, t, 0, hot=k, door=0, tod='late')
    vignette(c, .40)
def s_step(c, t, u, d):
    """One boot, one inch, and stop."""
    b = on(rule, 11) + .02; q = ease(ramp(u, .05, b - .12)); back = ease(ramp(u, b + .24, b + .50)); st = q * (1 - back)
    with Cam(c, lerp(1.0, 1.20, ease(ramp(u, 0, b))), 580, 960): F = current26(c, t, st, tod='late', mood='calm' if u < b else 'shock'); cross_(c, F[0] if u < b + .3 else 640, 1070, 80, u - b) if u > b else None
    if 0 < u - b < .12: wash(c, (1, .3, .25), .30 * (1 - (u - b) / .12))
    vignette(c, .40)
def s_stay(c, t, u, d):
    """Then he will stay in, thank you."""
    q = out_back(ramp(u, .06, .30), 1.4)
    with Cam(c, lerp(1.0, 1.06, u / d), 480, 800):
        def him(c): bust(c, 470, 724, 180, t, hands=((lerp(-1.0, .62, q), lerp(3.0, 1.52, q)), (lerp(1.0, -.62, q), lerp(3.0, 1.70, q))), bends=(1, -1), mood='cross', look=(1, 0), halo=False)
        window26(c, t, him, 'late', rain=.25); loosewire26(c, 830, 640, t, .5)
    vignette(c, .36)
def s_burn(c, t, u, d): jump26(c, t, u); vignette(c, .16)
def s_911(c, t, u, d):
    k = out_back(ramp(u, 0, .22), 1.2); b = on(rule, 24)
    def scr(c):
        text(c, 'EMERGENCY', 0, -350, 72, rgb('D8343C')); n = 0 if u < b - .02 else min(3, 1 + int((u - b + .02) / .17)); text(c, '911'[:n], 0, -110, 250, INK); c.new_path(); c.arc(0, 250, 120, 0, 2 * math.pi); fill_stroke(c, rgb('39C46D'), 16, INK); c.save(); c.translate(0, 250); c.rotate(-.8); rr(c, -70, -24, 140, 40, 18); fillc(c, PAPER); rr(c, -76, -26, 46, 66, 16); fillc(c, PAPER); rr(c, 30, -26, 46, 66, 16); fillc(c, PAPER); c.restore()
    bsky26(c, 'late', 900); c.rectangle(-300, 900, W + 600, 1500); fillc(c, '4A5266'); blink_ = blink(t); glow(c, 200, 1000, 420, rgb('FF9A2E'), .5 * blink_); glow(c, 900, 1000, 420, rgb('FF9A2E'), .5 * blink_); phone(c, 540, lerp(1500, 800, k), .86, -.03 + .01 * math.sin(t * 9), scr); two_hands(c, lerp(2100, 1350, k)); vignette(c, .36)
def s_wave(c, t, u, d):
    """Somebody means well. Not a step closer."""
    bsky26(c, 'late', 900); P = P26['late']; [(oval(c, -60 + 90 * i, 890, 74, 60 + 26 * (i % 3)), fillc(c, mix(rgb(P['tree']), rgb(P['sky'][-1]), .12))) for i in range(14)]; c.rectangle(-300, 905, W + 600, 1500); lgrad(c, 0, 905, 0, 1500, ((0, P['road'][0], 1), (1, P['road'][1], 1))); c.fill(); b = on(rule, 27) + .10
    def him(c, i, bx):
        if not i: return
        x, y = (bx[0] + bx[2]) / 2 - .020, bx[3] - .068; head(c, x, y, .064, 'shock', look=(1, 0), talk=.5 + .4 * math.sin(t * 20), lw=.008, halo=False)
        for k in (-1, 1): w = .022 * math.sin(t * 17 + k); hx, hy = x + k * .078 + w, y - .012; line(c, [(x + k * .05, y + .10), (hx + k * .012, y + .05), (hx, hy)], .040, INK); line(c, [(x + k * .05, y + .10), (hx + k * .012, y + .05), (hx, hy)], .025, TEAL); c.new_path(); c.arc(hx, hy, .024, 0, 2 * math.pi); fill_stroke(c, EMBER, .009, INK)
    with Cam(c, lerp(1.0, 1.04, u / d), 540, 1000):
        k = ramp(u, b - .1, b + .4); [chalk26(c, [(250 + 520 * math.cos(a), 1128 + 96 * math.sin(a)) for a in [-1.3 + 2.6 * i / 26 for i in range(int(2 + 25 * k))]], 15, rgb('FF6A6A'), t)] if k > 0 else None
        side26(c, 250, 1110, 900, 'hatch', 'F4C22E', .96, blink(t), .6, him); x = lerp(1180, 850, ease(ramp(u, 0, b))) + 110 * ease(ramp(u, b + .14, d)); f = u * 11; mv = 1 if u < b or u > b + .16 else 0; folk26(c, x, 1140, 440, 58, facing=-1, feet=((-.10 * math.cos(f) * mv - .05 * (1 - mv), -.04 * max(0, math.sin(f)) * mv), (.10 * math.cos(f) * mv + .05 * (1 - mv), -.04 * max(0, -math.sin(f)) * mv)), hands=((-.20, .02) if u < b else (-.24, -.08), (.05, .02)), lit=.96, mood='calm' if u < b else 'shock', look=(-1, 0)); umbrella26(c, x + 22, 900, 260, .96)
        if u > b: q = out_back(ramp(u, b, b + .18), 1.8); text(c, 'STAY BACK!', 560, 500, 130 * max(.05, q), PAPER, stroke=18)
    vignette(c, .26)
# ---------------- one hour, two, three ----------------
def s_h1(c, t, u, d): row26(c, t, 700 + 70 * u, 'late', .25, him=inside35); vignette(c, .26)
def s_h2(c, t, u, d): row26(c, t, 60 + 70 * u, 'late', .4, him=inside35); wash(c, rgb('E07A72'), .16); vignette(c, .30)
def s_h3(c, t, u, d): row26(c, t, 3560 + 80 * u, 'dusk', .8, him=inside35); vignette(c, .34)
def s_throw(c, t, u, d):
    """The police stay back, and have a good arm."""
    r = on(hours, 7) - .10; k = clamp(u / r * .56) if u < r else clamp(.56 + (u - r) * 1.6)
    with Cam(c, lerp(1.0, 1.05, u / d), 440, 900, dx=-220 * ease(ramp(u, r, d))):
        row26(c, t, 505, 'dusk', .6, only=(), poles=True, wires=False); [line(c, _sm(P_), 8, mix(INK, (.1, .12, .2), .3)) for P_ in (((450, 1082), (560, 1064), (700, 970), (860, 760), (1150, 480)), ((470, 1092), (620, 1080), (780, 1000), (930, 830), (1170, 560)))]; [cone26(c, x, 1150, 110) for x in (-20, 330)]; hx, hy = trooper26(c, 140, 1165, 470, k, t); v = (u - r) / .75
        if v < 0: bottle26(c, hx, hy - 40, 100, .3)
        else: bottle26(c, hx + 1000 * v, hy - 760 * v + 700 * v * v, 100, v * 14)
    vignette(c, .30)
def s_catch(c, t, u, d):
    """Through the window. More or less."""
    b = .30; v = u - b; q = clamp(u / b); hit = math.exp(-max(0, v) * 7) * (v > 0)
    with Cam(c, lerp(1.04, 1.10, u / d), 500, 780, dx=8 * hit * math.sin(v * 60)):
        def him(c):
            bust(c, 520, 800 + 16 * hit, 190, t, mood='calm' if v < 0 else 'shock' if v < .30 else 'happy', look=(-1, -.8) if v < 0 else (0, -1), tilt=.16 * hit, hands=((-.30, 1.5), (.30, 1.5)) if v > .42 else None, halo=False); (bottle26(c, 520, 1120, 140, 1.57) if v > .42 else None)
        window26(c, t, him, 'dusk', rain=.12); c.save(); path(c, ('M', 80, 1080), ('C', 60, 800, 90, 520, 190, 396), ('C', 230, 348, 300, 336, 380, 334), ('L', 850, 334), ('C', 930, 336, 960, 372, 975, 440), ('L', 1016, 1080), 'Z'); c.clip(); c.restore()
        if v < 0: bottle26(c, lerp(-160, 430, q), lerp(300, 610, q * q), 170, 6 * q)
        elif v < .42: bottle26(c, 430 - 190 * v, 610 - 900 * v + 2500 * v * v, 165, 6 + 12 * v)
        if 0 < v < .5: soundword(c, 'BONK', 300, 480, 150, SUN_L, v, .55, -20, -40, -.14)
    vignette(c, .32)
def s_dark(c, t, u, d):
    """One light after the other goes on in the cars."""
    k = ease(ramp(u, 0, .5)); row26(c, t, 2300 + 120 * u, 'dusk' if u < .02 else 'night', lerp(.3, 1, k), him=inside35); vignette(c, .40)
# ---------------- the light ----------------
def s_there(c, t, u, d):
    a = ramp(u, on(light, 3) - .20, on(light, 3) + .12)
    with Cam(c, lerp(1.10, 1.0, ease(u / d)), 640, 1000): field26(c, t, fence=False); (carrier(c, 730, 962, 74, t, walk=1, a=a, chalk=ck(t, a)) if a > .01 else None); nearwires26(c, t)
    vignette(c, .46)
def s_alone(c, t, u, d):
    """For a moment it is the frozen lake of the first night."""
    b = on(light, 7); sn = ease(ramp(u, b, b + .18)) * (1 - ease(ramp(u, b + .52, b + .72))); x = lerp(240, 800, u / d)
    with Cam(c, 1.0, 540, 900): field26(c, t, sn, dx=-140 * u); (snow(c, t, 1.2, 1, .85 * sn, (0, 1), .9) if sn > .02 else None); carrier(c, x, 1072, 236, t, walk=1, chalk=ck(t))
    vignette(c, .44)
def s_up(c, t, u, d):
    """Up to the wires."""
    x = lerp(980, 600, ease(u / d))
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 1000): field26(c, t, fence=False, dx=60 * u); carrier(c, x, 1090, 300, t, walk=1 - ramp(u, d - .12, d), face=-1, chalk=ck(t)); nearwires26(c, t, y=1360)
    vignette(c, .46)
def s_ribbon(c, t, u, d):
    """He ties it where one should stop."""
    b = on(light, 19); k = ease(ramp(u, .10, .42)); tied = u > b; x, y = fieldpost26(4); P = (x + 6, y - 104)
    with Cam(c, lerp(1.35, 1.55, ease(u / d)), x, 1020, dx=540 - x + 40, dy=-190): field26(c, t); carrier(c, x + 118, 1098, 330, t, walk=0, face=-1, bend=.42 * k * (1 - ease(ramp(u, b + .25, b + .6))), reach=(P[0] + 10, P[1]) if u < b + .2 else None, chalk=ck(t)); (bow(c, P[0], P[1], 62, t, .5, .95, tails=clamp((u - .3) / max(.05, b - .3))) if u > .3 else None)
    line(c, [(-80, 1330), (1160, 1170)], 46, rgb('070B1C')); [line(c, [(xx, 1240 + 60 * j - .13 * xx + 34 * math.sin(xx / 170 + j)) for xx in range(-40, W + 60, 24)], 9, rgb('0A1024')) for j in range(2)]; glow(c, 80, 1500, 300, rgb('FF9A2E'), .6 * blink(t)); glow(c, 960, 1560, 300, rgb('FF9A2E'), .6 * blink(t)); vignette(c, .44)
# ---------------- 6:13 AM ----------------
def s_sun(c, t, u, d):
    v = View26(z=1.2 + 3.6 * ease(u / d) * .6 + 2.2 * u / d)
    with Cam(c, 1.02, 540, 800): highway26(c, t, v, 'dawn', None, haz=0, brake=0, per=PER, sun=.5 + .5 * ease(u / .8))
    glow(c, 540, 720, 900, rgb('FFE9A8'), .40); vignette(c, .10)
def s_still(c, t, u, d):
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 860, rot=.02 * u / d): above26(c, t, 'dawn', 34, 0); x, y = slotxy26(*GAP26); [chalk26(c, P, 6, CHALK, t, .8, 1.2, seed=i) for i, P in enumerate(outline35())]
    poly(c, [(-100, -100), (700, -100), (1180, 1920), (300, 1920)]); fillc(c, (1, .92, .66), .10); vignette(c, .14)
def s_empty(c, t, u, d):
    """The same two windows as last night."""
    b = on(sun, 13) - .06; row26(c, t, 700 + 60 * u if u < b else 3560 + 60 * (u - b), 'dawn', 0, 0, people=False, empty=True); vignette(c, .22)
# ---------------- 10:30 PM ----------------
def s_off(c, t, u, d):
    T3 = tuple(q - START['s_off'] for q in OFF3)
    with Cam(c, lerp(1.0, 1.06, u / d), 540, 800, dy=sum(7 * math.exp(-(u - a) * 16) for a in T3 if u > a)): switch26(c, t, u, T3)
    vignette(c, .44)
def s_queue(c, t, u, d):
    a = on(why, 12)
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 330, 1050): queue26(c, t, u, ramp(u, a - .1, a + .75))
    vignette(c, .34)
def s_load(c, t, u, d):
    """Count them."""
    a, b, e = on(why, 16), on(why, 18), on(why, 20); K = ((0, -250), (b - .12, -1050), (b + .26, -1500), (e - .10, -1560), (e + .28, -2010), (d, -2030)); x = K[-1][1]
    for (p, q), (r, s) in zip(K, K[1:]):
        if u <= r: x = lerp(q, s, ease((u - p) / (r - p)) if (p, r) != (0, K[1][0]) else (u - p) / (r - p)); break
    bsky26(c, 'night', 860); c.rectangle(-300, 1060, W + 600, 1200); lgrad(c, 0, 1060, 0, 1700, ((0, '2A3150', 1), (1, '12162E', 1))); c.fill(); [line(c, [(xx - (t * 700) % 300, 1262), (xx + 140 - (t * 700) % 300, 1262)], 14, rgb('B08A3C'), .8) for xx in range(-300, W + 400, 300)]; bus26(c, x, 1190, t)
    for w0, n, s in ((a - .02, '33', 'GROWNUPS'), (b - .02, '14', 'KIDS'), (e - .02, '1', 'DOG')):
        nx = {'33': b, '14': e, '1': 99}[n] - .06
        if w0 < u < nx: q = out_back(ramp(u, w0, w0 + .18), 2); text(c, n, 540, 400 + 0, 0.1, PAPER) if False else None; w1, w2 = tw(n + ' ', 170), tw(s, 100); xx = 540 - (w1 + w2) / 2; c.save(); c.translate(540, 370); c.scale(max(.05, q), max(.05, q)); c.translate(-540, -370); text(c, n, xx, 425, 170, SUN, stroke=20, align='l'); text(c, s, xx + w1, 425, 100, PAPER, stroke=15, align='l'); c.restore()
    vignette(c, .22)
def s_shut(c, t, u, d):
    """The five hours in two seconds. Not one door opens."""
    k = u / d; z = lerp(1.06, 1.0, k)
    with Cam(c, z, 540, 900):
        above26(c, t, 'storm', 34, blink(t))
        for tod, a, b in (('dusk', .16, .36), ('night', .48, .68)):
            q = ease(ramp(k, a, b))
            if q > .01: c.push_group(); above26(c, t, tod, 34, blink(t), bulbs=.9 if tod == 'night' else .3); c.pop_group_to_source(); c.paint_with_alpha(q)
        car35(c, t, 1, lerp(.95, .6, ramp(k, .4, .7)))
    vignette(c, .40)
def s_home(c, t, u, d):
    """Everybody. And somewhere a pole creaks."""
    SUNNY[0] = 1.0; T = (on(end, 6) - .10, on(end, 8) - .10, on(end, 10) - .12); crack = d - .42; f = t * 7; ln = 1.1 * ramp(u, crack, d + .10) ** 2.0
    him = lambda c: heropack(c, lerp(110, 640, u / d), 1196, 300, t, mood='happy' if u < crack else 'shock', look=(.4, 0) if u < crack else (.6, -1), feet=((-.12 * math.cos(f), -.05 * max(0, math.sin(f))), (.12 * math.cos(f), -.05 * max(0, -math.sin(f)))), hands=((-.14 - .05 * math.sin(f), .17), (.14 + .05 * math.sin(f), .17)))
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 1000): homes26(c, t, lambda i: ease(ramp(u, T[i], T[i] + .22)), ln, him=him)
    vignette(c, .10)

SHOTS = [(0, s_domino), (hook.at(6) - .10, s_fall), (hook.at(8) - .06, s_stuck), (true.t0 - .06, s_real), (true.at(5) - .08, s_count), (true.at(11) - .08, s_nobody), (made.t0 - .06, s_pencil), (made.at(9) - .06, s_you), (made.at(11) - .10, s_lamp), (title.t0 - .10, s_title),
         (inch.t0 - .06, s_inch), (inch.at(8) - .08, s_spark), (inch.at(11) - .10, s_hum), (dead.t0 - .08, s_dead), (cold.t0 - .06, s_driver), (cold.at(6) - .08, s_minus), (cold.at(10) - .14, s_august),
         (rule.t0 - .06, s_alive), (rule.at(3) - .06, s_step), (rule.at(12) - .06, s_stay), (rule.at(18) - .06, s_burn), (rule.at(22) - .06, s_911), (rule.at(25) - .06, s_wave),
         (hours.t0 - .06, s_h1), (hours.at(2) - .06, s_h2), (hours.at(3) - .06, s_h3), (hours.at(4) - .06, s_throw), (hours.at(9) - .10, s_catch), (hours.at(12) - .06, s_dark),
         (light.t0 - .06, s_there), (light.at(4) - .10, s_alone), (light.at(10) - .08, s_up), (light.at(16) - .08, s_ribbon), (sun.t0 - .06, s_sun), (sun.at(5) - .08, s_still), (sun.at(11) - .20, s_empty),
         (why.t0 - .06, s_off), (why.at(9) - .06, s_queue), (why.at(16) - .10, s_load), (end.t0 - .06, s_shut), (end.at(6) - .10, s_home)]
START = {f.__name__: a for a, f in SHOTS}; STARTS = [a for a, _ in SHOTS] + [TOTAL]
LABEL = {'s_off': '10:30 PM', 's_queue': '10:30 PM', 's_load': None, 's_shut': None, 's_real': None}
DAY = {'s_sun', 's_still', 's_empty', 's_home'}
def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; SUNNY[0] = 0.0; c_[0] = c
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm in LABEL:
        if LABEL[nm]: k = out_back(clamp((t - START[nm]) / .22), 1.5) if nm == 's_off' else 1; rr(c, 300, 152, 480, 124, 62); c.set_source_rgba(*INK, .86); c.fill(); text(c, LABEL[nm], 540, 242, 84 * max(.05, k), SUN_L)
    elif nm != 's_title': night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm in DAY else 0)
    draw_caption(c, CH, t, CAP_Y)
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep26_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
