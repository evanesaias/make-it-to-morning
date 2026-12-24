"""Episode 9: a knock in a winter blackout, mostly a talk through a door. One choice, drawn on the door itself. The narrator never says whose house it is, and the pictures play fair: watch the keys, the coat, the drawer, the cat and the address."""
import sys
from assets_street import *
from assets_street import _c
from assets_camp import bubble

SAY['man'] = rgb('9CC8FF')
PLAN = [('hook', 0, .18), ('call', .12, .18), ('live', .46, .10), ('sure', .10, .22), ('title', .06, .34), ('q1', .10, 1.0), ('a1', .06, .18), ('nine', .08, .14), ('disp', .10, .24), ('light', .12, .22), ('lamp', .10, .26), ('mid', .18, .10), ('cat', .12, .62), ('ring', .14, .14), ('empty', .12, .18), ('couch', .18, .95), ('sun', .16, .60), ('end', .12, 1.80)]
L, TOTAL = timeline('ep09', PLAN)
CH = join_caption(caption_chunks(L), 'end', 2, TOTAL)   # "it was your house" must never stand alone
hook, call, live, sure, title, q1, a1, nine, disp, light, lamp_, mid_, cat_, ring, empty, couch, sun, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and ch['t0'] > hook.at(10) - .10 or ch['key'] == 'a1' and ch['words'][0][0] == 'NEVER': ch['col'] = EMBER
M0, M1 = 1251, 1879      # 8:51 PM to sunrise at 7:19
minute = clock([(0, 1251), (call.t0 - .1, 1251), (call.t0, 1252), (title.t0, 1253), (q1.t0, 1254), (a1.t0, 1256), (nine.t0, 1258), (light.t0, 1263), (lamp_.t0, 1266), (mid_.t0 - .34, 1270), (mid_.t0 + .06, 1440), (ring.t0 - .34, 1444), (ring.t0 + .06, 1620), (sun.t0 - .36, 1624), (sun.t0 + .04, 1879), (TOTAL, 1882)])
DK = (.018, .024, .070)      # the colour of a shape in the dark
K0 = hook.words[5][2] + .05
KNOCKS = [K0, K0 + .16, K0 + .32, live.t0 - .40, live.t0 - .27, live.t0 - .14, mid_.at(6) + .34, mid_.at(6) + .48, TOTAL - .92, TOTAL - .76, TOTAL - .60]
def knk(t): return sum(math.exp(-(t - k) * 15) * math.cos((t - k) * 44) for k in KNOCKS if 0 <= t - k < .5)
def fist(t): return max([0.0] + [math.exp(-abs(t - k) * 16) for k in KNOCKS])          # 1 when the fist touches the door
def dim(c, a, col=(.03, .03, .09)): wash(c, col, a)
def cross(c, x, y, s, k):
    if k > 0: q = max(.02, out_back(k / .2, 2)); [line(c, [(x - s * q, y - s * q * m), (x + s * q, y + s * q * m)], w * s, col) for w, col in ((.50, INK), (.28, rgb('F0283C'))) for m in (1, -1)]
def redflash(c, u): wash(c, (1, .2, .2), .28 * (1 - u / .16)) if 0 < u < .16 else None

# ---------------- hook ----------------
OFF = (.42, .60, .78, .96)
def lit(t, i): x = t - OFF[i]; return 1.0 if x < 0 else (.0 if x > .16 else (.7 if int(x * 40) % 2 else .1))
def s_dark(c, t, u, d):
    """Four houses, four lamps, one after the other. (Somebody is out there in the snow, and one door stands open.)"""
    dk = ease(ramp(t, OFF[0], OFF[3] + .2)); on = [lit(t, i) for i in range(4)]
    with Cam(c, 1.03 + .10 * ease(u / d), 560, 900):
        blit(c, street_bg('night'), -160, 0); blit(c, street_bg('dark'), -160, 0, dk)
        for i, (x, n) in enumerate(((-90, '12'), (330, '14'), (750, '16'), (1170, '18'))): rowhouse(c, x, 1130, 410, t, on[i], 0, n, 0, .85 if i == 2 else 0)
        lamp_post(c, 520, 1210, 640, lit(t, 3)); man(c, 660, 1330, 300, mix(DK, (.10, .14, .34), .4 * (1 - dk)), t, arm=(.10, -.12), hair_up=1, glint=.0); soft(c, 660, 1334, 90, 14, (0, 0, .05), .5); flakes(c, t, 1, 1.3, .95)
    vignette(c, .45)
def outside_man(c, t, x=292, s=640, arm=None, lean=.3, glint=.7, **k): man(c, x + 26 * fist(t), DGY + 2, s, DK, t, arm=arm or (.20 + .035 * fist(t), -.06 - .02 * fist(t)), arml=(-.06, .24), hair_up=1, glint=glint, facing=1, lean=lean, snowy=.5, **k)
def s_cut(c, t, u, d):
    """Both sides of one door."""
    k = knk(t)
    with Cam(c, 1.02 + .07 * ease(u / d), 540, 860, 9 * k, 4 * k): doorcut(c, t, k, lambda c: outside_man(c, t), lambda c: (soft(c, 800, DGY, 150, 20, (0, 0, .03), .6), hero(c, 806, DGY - 2, 560, mood='shock', look=(-1.3, 0), facing=-1, feet=((-.10, -.05), (.10, 0)), hands=((-.20, .03), (.20, .02)), lean=.10, pack=True)))
    vignette(c, .5)
def door_shape(c, t, x=540, s=800, y=1330, press=0.0, **k): man(c, x, y, s, (.05, .07, .18), t, arm=(.10 + .02 * press, -.17), arml=(-.10 - .02 * press, -.17), hair_up=1, glint=k.pop('glint', .8), **k)
def s_knob(c, t, u, d):
    """Do not."""
    a = hook.at(11) - STARTS[SHOT_I['s_knob']]; k = ease(ramp(u, .0, a + .10)); bk = ease(ramp(u, a + .14, a + .30)); rx, ry = lerp(1010, 800, k) + 120 * bk, lerp(1260, 900, k) + 80 * bk
    with Cam(c, 1.42 + .06 * u / d, 640, 800, shake(t, hook.at(11), 12)):
        hallway(c, t); front_door(c, t, .10, 0, lambda c: door_shape(c, t)); soft(c, 740, 860, 300, 260, rgb('BFD0FF'), .16); mitt(c, rx, ry, .62, -.55, 1); cross(c, 718, 840, 120, u - a - .04)
    redflash(c, u - a - .04); vignette(c, .55)

# ---------------- how he got in ----------------
def s_run(c, t, u, d):
    """The same house, again and again and again."""
    z = 620 * u + 90; blit(c, street_bg('dark'), -160, 0); ph = t * 13
    with Cam(c, 1.04, CX, 1000, 0, 5 * math.sin(ph * 2)):
        for i in range(-1, 7): x = i * 430 - z; rowhouse(c, x, 1110, 420, t, 0, 0, '', 0, 0) if -260 < x < W + 260 else None
        wash(c, (.10, .14, .34), .10); c.rectangle(-60, 1112, W + 120, H); lgrad(c, 0, 1112, 0, H, ((0, '3E4F8E', .9), (1, '141C40', 1))); c.fill(); [line(c, [((i * 260 - z * 1.6) % 1900 - 400, 1180 + (i * 71) % 420), ((i * 260 - z * 1.6) % 1900 - 230, 1180 + (i * 71) % 420)], 12, (1, 1, 1), .22) for i in range(9)]
        x = 500 + 20 * math.sin(t * 2); glow(c, x, 800, 330, rgb('BFD0FF'), .26); hero(c, x, 1268, 560, lean=.34, feet=((.20 * math.cos(ph), -.10 * max(0, math.sin(ph))), (-.20 * math.cos(ph), -.10 * max(0, -math.sin(ph)))), hands=((-.20, .10), (.12, -.20)), mood='cold', look=(1.1, .1)); c.new_path(); c.move_to(x - 280, 1290); c.curve_to(x - 160, 1226, x + 160, 1226, x + 300, 1290); c.line_to(x + 300, 1400); c.line_to(x - 280, 1400); c.close_path(); fillc(c, rgb('3A4A86')); [puff(c, x - 60 - 200 * v, 1240 - 70 * v + 16 * i, 16 + 34 * v, (.75, .82, 1), .6 * (1 - v)) for i in range(5) for v in ((t * 2.2 + i / 5) % 1,)]
    snow(c, t, 2.6, .7, 1, (0, 1, 2)); wash(c, (.60, .68, .95), .06); vignette(c, .5)
def s_slip(c, t, u, d):
    """In, back against the door, chain on."""
    sl = ease(ramp(u, 0, .14)); a = .62; ch = 1 if u > a else 0; pant = abs(math.sin(t * 9))
    with Cam(c, 1.10 + .05 * u / d, 540, 820, shake(t, STARTS[SHOT_I['s_slip']] + .12, 18), shake(t, STARTS[SHOT_I['s_slip']] + .12, 10, 7, 40)):
        hallway(c, t); coats(c, .08); front_door(c, t, .10, 0, None, ch, 1 if u > .86 else 0); [puff(c, 540 + (i - 5) * 80 + 60 * (i - 5) * u, 1200 - 40 * math.sin(i) - 60 * u, 40 + 60 * u, (.80, .86, 1), .6 * max(0, 1 - u * 1.6)) for i in range(11)]
        x, y, r = 430, 930 - 8 * pant, 150; h = (1.65, -.72) if .30 < u < 1.0 else (.95, 2.6); bust(c, x, y, r, t, hands=((-1.0, 2.6), h), bends=(1, -1), mood='shock' if u < .5 else 'tired', look=(1.1, -.3) if u > .3 else (0, 0), talk=.2 + .5 * pant)
    vignette(c, .52)
def s_lucky(c, t, u, d):
    """The door was open. The keys are still on the hook."""
    k = ease(ramp(u, .3, d)); sw = .22 * math.exp(-u * 1.1) * math.sin(u * 9)
    with Cam(c, 1.12 + .22 * k, 760, 640):
        hallway(c, t, .10); front_door(c, t, .16, 0, None, 1, 1, x=330); box(c, 720, 470, 250, 46, 12, _c('9A6240', .55), 14); catkeys(c, 800, 530, 210, .30, sw); c.arc(910, 530, 16, 0, 2 * math.pi); fill_stroke(c, _c(SUN, .6), 9); soft(c, 800, 620, 260, 260, rgb('CFE0FF'), .16)
        bust(c, 480, 910, 150, t, hands=((-1.75, 1.25), (1.75, 1.25)), bends=(-1, 1), mood='happy' if u < 1.0 else 'calm', look=(0, 0) if u < 1.0 else (1.3, -1.2), tilt=.06 * math.sin(t * 4))
    vignette(c, .5)
def s_live(c, t, u, d):
    """Two fists and a pair of horns."""
    k = knk(t); tk = talk_amt(live, t)
    with Cam(c, 1.50 + .08 * u / d, 540, 640, 12 * k + 3 * noise(t * 13) * (tk > 0), 6 * k):
        hallway(c, t); front_door(c, t, .12, k, lambda c: door_shape(c, t, press=fist(t), s=820, y=1320, shiver=1.0 if tk else 0)); [line(c, [(540 + sd * (190 + 30 * j), 420 + 90 * j), (540 + sd * (240 + 40 * j + 30 * fist(t)), 396 + 90 * j)], 12, PAPER, fist(t)) for sd in (-1, 1) for j in (0, 1, 2)]
    vignette(c, .52)
def s_sure(c, t, u, d):
    """Sure."""
    with Cam(c, 1.05 + .07 * u / d, CX, 840):
        hallway(c, t, .10); coats(c, .16, 150, 420); soft(c, 560, 860, 520, 520, rgb('BFD0FF'), .20); bust(c, 560, 850, 235, t, hands=((.35, 2.35), (-.35, 2.55)), bends=(1, -1), mood='smug', look=(1.1 * ease(ramp(u, .1, .3)), -.1), tilt=.07)
    vignette(c, .5)
def s_title(c, t, u, d):
    """From the street: a dark house, a small shape at the door, a face in the window."""
    k = ease(u / d)
    with Cam(c, 1.10 - .06 * k, 540, 1100):
        blit(c, street_bg('dark'), -160, -10); c.rectangle(-60, 1090, W + 120, 60); fillc(c, '2C3A6E'); rowhouse(c, -60, 1290, 560, t, 0, 0, '', 0); rowhouse(c, 1140, 1290, 560, t, 0, 0, '', 0)
        def who(c, x, y, w, h): glow(c, x, y + h * .12, w * .8, rgb('CFE0FF'), .5); head(c, x, y + h * .22, w * .27, mood='scared', look=(-1.2, .3))
        rowhouse(c, 540, 1290, 600, t, 0, 0, '', 0, 0, who); man(c, 404, 1296, 330, DK, t, arm=(.03, -.22 + .05 * math.sin(t * 9)), hair_up=1, glint=0); flakes(c, t, 1, 1.4, .95)
    lgrad(c, 0, 0, 0, 900, ((0, '060A1C', .72), (.7, '060A1C', .42), (1, '060A1C', 0))); c.rectangle(0, 0, W, 900); c.fill()
    with Cam(c, .97, CX, 600): title_words(c, u, 600)
    vignette(c, .5)

# ---------------- open up, or keep it shut ----------------
def lock_icon(c, x, y, s): c.new_path(); c.arc(x, y - s * .12, s * .26, math.pi, 2 * math.pi); c.line_to(x + s * .26, y + .05 * s); c.move_to(x - s * .26, y - s * .12); c.line_to(x - s * .26, y + .05 * s); c.set_source_rgb(*INK); c.set_line_width(s * .22); c.stroke_preserve(); c.set_source_rgb(*rgb('C9CFE6')); c.set_line_width(s * .10); c.stroke(); box(c, x - s * .42, y, s * .84, s * .62, s * .10, SUN, s * .08); c.arc(x, y + s * .26, s * .09, 0, 2 * math.pi); fillc(c, INK); line(c, [(x, y + s * .26), (x, y + s * .44)], s * .08, INK)
def ice_icon(c, x, y, s):
    for w, col in ((.20, INK), (.10, rgb('8FD0FF'))):
        for i in range(3): a = i * math.pi / 3 + math.pi / 2; line(c, [(x - math.cos(a) * s * .5, y - math.sin(a) * s * .5), (x + math.cos(a) * s * .5, y + math.sin(a) * s * .5)], s * w, col); [line(c, [(x + sg * math.cos(a) * s * .30, y + sg * math.sin(a) * s * .30), (x + sg * math.cos(a) * s * .30 + math.cos(a + sg2 * 1.0) * s * .18 * sg, y + sg * math.sin(a) * s * .30 + math.sin(a + sg2 * 1.0) * s * .18 * sg)], s * w * .8, col) for sg in (-1, 1) for sg2 in (-1, 1)]
def s_peep(c, t, u, d):
    """One eye at the peephole."""
    a, b = q1.at(3) - .08, q1.at(8) - .08; bl = 1 - ease(ramp(u, 0, .18)); fr = t > b
    with Cam(c, 1.0 + .05 * u / d, CX, 720):
        def scene(c):
            man(c, 540, 1420, 900, (.035, .045, .13), t, arm=(.12, -.05 + .03 * math.sin(t * 10)) if not fr else None, arml=(-.16, .16) if not fr else None, hug=1 if fr else 0, shiver=1.6 if fr else .3, head_scale=1.55, hair_up=1, glint=.95, snowy=.8)
        peephole(c, t, scene)
        for t0, x, y, ic in ((a, 200, 470, lock_icon), (b, 880, 470, ice_icon)):
            if t > t0:
                q = out_back((t - t0) / .24, 1.9)
                with Cam(c, max(.02, q), x, y): c.arc(x, y, 112, 0, 2 * math.pi); fill_stroke(c, PAPER, 16); ic(c, x, y + (0 if ic is ice_icon else -14), 130)
    if bl > .01: c.rectangle(0, 0, W, 720 * bl + 1); fillc(c, (0, 0, 0)); c.rectangle(0, H - 1000 * bl, W, 1000 * bl + 1); fillc(c, (0, 0, 0))
    vignette(c, .3)
def plate(c, x, y, w, h, col, lab, name, icon, t0, t, ans, right):
    """One half of the door: a painted panel that is also a card."""
    k = out_back((t - t0) / .28, 1.5); done = t >= ans
    if t < t0: return
    z = 1.0; al = 0
    if done: v = ease((t - ans) / .2); z = 1 + (.045 if right else -.05) * v; al = 0 if right else .62 * v
    with Cam(c, max(.02, k) * z, x, y):
        rr(c, x - w / 2, y - h / 2 + 12, w, h, 44); c.set_source_rgba(0, 0, 0, .35); c.fill(); rr(c, x - w / 2, y - h / 2, w, h, 44); fill_stroke(c, PAPER, 15); c.save(); rr(c, x - w / 2 + 8, y - h / 2 + 8, w - 16, h - 16, 36); c.clip(); c.rectangle(x - w / 2, y - h / 2, 310, h); fillc(c, mix(col, PAPER, .68)); c.restore(); icon(c, x - w / 2 + 158, y, 1.0)
        for j, q in enumerate(lab): text(c, q, x + 150, y + 26 + (j - (len(lab) - 1) / 2) * 84, 80, INK)
        c.arc(x - w / 2 + 26, y - h / 2 + 26, 58, 0, 2 * math.pi); fill_stroke(c, col, 13); text(c, name, x - w / 2 + 26, y - h / 2 + 52, 72, PAPER)
        if al: rr(c, x - w / 2, y - h / 2, w, h, 44); c.set_source_rgba(.10, .10, .22, al); c.fill(); cross(c, x - w / 2 + 158, y, 96, t - ans - .03)
        if done and right:
            q = max(.02, out_back((t - ans - .03) / .24, 2.4))
            with Cam(c, q, x + w / 2 - 34, y - h / 2 + 26): c.arc(x + w / 2 - 34, y - h / 2 + 26, 70, 0, 2 * math.pi); fill_stroke(c, rgb('39C46D'), 14); line(c, [(x + w / 2 - 66, y - h / 2 + 28), (x + w / 2 - 42, y - h / 2 + 52), (x + w / 2 + 2, y - h / 2 - 2)], 20, PAPER)
def ic_open(c, x, y, s): box(c, x - 82, y - 128, 164, 256, 8, 'FBF3E3', 13); c.rectangle(x - 62, y - 108, 124, 236); fill_stroke(c, rgb('16204A'), 9); man(c, x + 6, y + 126, 190, (.03, .04, .10), 0, arm=(.12, -.10), hair_up=1, glint=.9); poly(c, [(x - 62, y - 108), (x - 128, y - 134), (x - 128, y + 152), (x - 62, y + 128)]); fill_stroke(c, rgb('2E5FA8'), 11)
def ic_shut(c, x, y, s): box(c, x - 92, y - 128, 184, 256, 8, 'FBF3E3', 13); c.rectangle(x - 72, y - 108, 144, 236); fill_stroke(c, rgb('2E5FA8'), 9); c.arc(x + 44, y + 30, 13, 0, 2 * math.pi); fill_stroke(c, SUN, 8); [line(c, [(x + 30, y - 40), (x + 74, y - 22), (x + 118, y - 44)], w, col) for w, col in ((24, INK), (11, rgb('E8ECFF')))]
def s_choice(c, t, u, d):
    """The question is painted on the door."""
    ans = a1.t0 - .02; T0 = q1.t1 + .02; k = shake(t, ans, 14)
    with Cam(c, 1.0 + .02 * u / d, CX, 800, k):
        c.set_source_rgb(*_c('2E5FA8', .62)); c.paint(); [line(c, [(i * 135, -60), (i * 135, H + 60)], 7, INK, .18) for i in range(9)]; box(c, 60, 300, 960, 860, 40, _c('244C88', .66), 18); c.arc(1000, 1300, 46, 0, 2 * math.pi); fill_stroke(c, _c(SUN, .8), 18); rr(c, 420, 1210, 240, 40, 12); fill_stroke(c, _c('C9A24A', .8), 13)
        plate(c, 540, 520, 800, 300, EMBER, ('OPEN', 'UP'), 'A', ic_open, q1.at(9) - .04, t, ans, False); plate(c, 540, 950, 800, 300, TEAL, ('KEEP IT', 'SHUT'), 'B', ic_shut, q1.at(12) - .04, t, ans, True)
        if T0 <= t < ans:
            v = (t - T0) / (ans - T0); n = max(1, 3 - int(v * 3)); fr = (v * 3) % 1
            with Cam(c, 1 + .16 * (1 - ease(fr * 2.5)), 540, 735): c.arc(540, 735, 72, 0, 2 * math.pi); fill_stroke(c, INK, 7, PAPER); c.set_line_width(14); c.set_source_rgb(*SUN); c.arc(540, 735, 60, -math.pi / 2, -math.pi / 2 + 2 * math.pi * max(.001, 1 - v)); c.stroke(); text(c, str(n), 540, 765, 86, PAPER)
    vignette(c, .42)
def s_try(c, t, u, d):
    """Through the door is fine."""
    q = out_back((u - .22) / .24, 1.6); up = ease(ramp(u, .7, .9))
    with Cam(c, 1.02 + .05 * u / d, 560, 860):
        doorcut(c, t, 0, lambda c: man(c, 280, DGY + 2, 640, DK, t, arm=(.12, .10 - .34 * up), arml=(-.12, .10 - .34 * up), hair_up=1, glint=.8, snowy=.6), lambda c: (soft(c, 800, DGY, 150, 20, (0, 0, .03), .6), hero(c, 790, DGY - 2, 580, mood='smug', look=(-1.2, 0), facing=-1, lean=-.10, hands=((-.17, -.11), (.17, .12)), talk=.15 + .8 * abs(math.sin(t * 10)))))
        if u > .22:
            with Cam(c, max(.02, q), 760, 640, rot=.02): bubble(c, 800, 420, 460, 168, (760, 600)); text(c, 'NICE TRY!', 800, 452, 96, INK)
    vignette(c, .48)
def s_crowd(c, t, u, d):
    """Never alone: one cap, one coat rack, one broom, one cat."""
    j = 8 * math.sin(t * 12); q = out_back((u - .16) / .24, 1.6); S = (.10, .07, .16)
    with Cam(c, 1.02 + .06 * u / d, 540, 800):
        c.set_source_rgb(*_c('E9C46A', .22)); c.paint(); [line(c, [(-60, i * 74), (W + 60, i * 74)], 6, INK, .5) for i in range(28)]; box(c, 90, 420, 900, 640, 10, _c('FBF3E3', .42), 20); c.rectangle(140, 470, 800, 540); lgrad(c, 0, 470, 0, 1010, ((0, 'DCE8FF', .95), (1, '8FA6E0', .95))); c.fill(); c.save(); c.rectangle(140, 470, 800, 540); c.clip()
        c.save(); c.translate(430 + j, 800); c.new_path(); c.arc(0, 0, 104, 0, 2 * math.pi); fillc(c, S); c.new_path(); c.move_to(-108, -30); c.curve_to(-108, -150, 108, -150, 108, -36); c.line_to(178, -34); c.line_to(170, -8); c.line_to(-100, -20); c.close_path(); fillc(c, S); rr(c, -130, 112, 260, 300, 70); fillc(c, S); line(c, [(-110, 180), (-190, 120), (-196, 40)], 46, S); line(c, [(110, 180), (196, 130), (230, 60)], 46, S); c.restore()
        line(c, [(228, 1010), (228, 640)], 22, S); [line(c, [(228, 690), (228 + dx, 640)], 16, S) for dx in (-60, 60)]; oval(c, 228, 610, 92, 22); fillc(c, S); rr(c, 176, 540, 104, 74, 14); fillc(c, S); c.new_path(); c.move_to(150, 720); c.curve_to(170, 680, 286, 680, 306, 720); c.line_to(320, 1010); c.line_to(136, 1010); c.close_path(); fillc(c, S)      # a coat rack in a top hat
        line(c, [(680 + j * 1.6, 1010), (660 + j * 2.2, 720)], 22, S); poly(c, [(610 + j * 2.2, 730), (712 + j * 2.2, 722), (730 + j * 2.4, 590), (582 + j * 2.4, 600)]); fillc(c, S)      # the broom he is waving
        c.save(); c.translate(840, 1010); [poly(c, [(k * 60 - 26, -196), (k * 60 + 4 * k, -264), (k * 60 + 26, -196)]) or fillc(c, S) for k in (-1, 1)]; oval(c, 0, -160, 82, 66); fillc(c, S); oval(c, 0, -30, 88, 100); fillc(c, S); c.restore(); [line(c, [(140, 470 + i * 45), (940, 470 + i * 45)], 6, (.35, .42, .66), .35) for i in range(13)]; c.restore(); c.rectangle(140, 470, 800, 540); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke(); rr(c, 60, 1056, 960, 44, 14); fill_stroke(c, rgb('8FA0DA'), 15)
        if u > .16:
            with Cam(c, max(.02, q), 430, 560, rot=-.02): bubble(c, 540, 366, 800, 140, (450, 640)); text(c, 'ALL SIX OF US SAY NO!', 540, 391, 72, INK)
        flakes(c, t, 1, 1.4, .8)
    vignette(c, .48)
def dialpad(c, n, t, y0=-150):
    text(c, '911'[:n] or ' ', 0, -300, 190, INK); line(c, [(-200, -250), (200, -250)], 7, rgb('C9CFE6'))
    for i, k in enumerate('123456789*0#'): x, y = -150 + (i % 3) * 150, y0 + (i // 3) * 132; hot = (k == '9' and n == 1) or (k == '1' and n >= 2); c.arc(x, y, 56, 0, 2 * math.pi); fillc(c, 'DDE3F6' if not hot else SUN); text(c, k, x, y + 22, 64, INK)
    c.arc(0, 420, 62, 0, 2 * math.pi); fillc(c, '39C46D'); c.save(); c.translate(0, 420); c.rotate(-.75); line(c, [(-26, 0), (-26, -10), (26, -10), (26, 0)], 15, PAPER); c.restore()
def s_dial(c, t, u, d):
    n = 1 + (u > .52) + (u > .80) if u > .24 else 0
    with Cam(c, 1.0 + .06 * u / d, CX, 840):
        hallway(c, t); soft(c, 540, 760, 620, 700, rgb('DCE6FF'), .34); phone(c, 540, 760, .88, .03, lambda c: dialpad(c, n, t)); two_hands(c, 1290)
    vignette(c, .5)
def s_addr(c, t, u, d):
    """He gives them his address. His."""
    a = nine.at(5) - .02; q = out_back((t - a) / .26, 1.6); tk = .15 + .8 * abs(math.sin(t * 10)) if t > a else 0
    with Cam(c, 1.02 + .06 * u / d, CX, 860):
        hallway(c, t, .06); coats(c, .10, 130, 470); x, y, r = 500, 900, 200; soft(c, x + 200, y, 420, 420, rgb('DCE6FF'), .32); bust(c, x, y, r, t, hands=((-1.0, 2.8), (1.24, .62)), bends=(1, -1), front=(True, False), mood='calm', look=(0, 0) if t > a else (.4, .2), talk=tk); c.save(); c.translate(x + r * 1.06, y + r * .26); c.rotate(.12); rr(c, -r * .18, -r * .62, r * .36, r * 1.24, r * .12); fill_stroke(c, rgb('2B2F5C'), 15); c.restore(); c.arc(x + r * 1.28, y + r * .42, r * .29, 0, 2 * math.pi); fill_stroke(c, EMBER, 19)
        if t > a:
            with Cam(c, max(.02, q), 520, 600, rot=.015): bubble(c, 540, 430, 820, 200, (520, 690)); text(c, '14 MAPLE STREET', 540, 466, 100, INK)
    vignette(c, .48)
def s_map(c, t, u, d):
    """What the operator sees."""
    pin = ramp(u, .16, .46); cr = ease(ramp(t, disp.at(2) - .3, disp.t1 + .05))
    with Cam(c, 1.0 + .05 * u / d, 403, 760, shake(t, STARTS[SHOT_I['s_map']] + .40, 9)):
        maple_map(c, t, pin, cr); rr(c, 70, 1190, 0, 0, 1); c.new_path()
        x, y, r = 850, 440, 96; c.arc(x, y, 150, 0, 2 * math.pi); fill_stroke(c, rgb('1D3F5C'), 14, PAPER); c.save(); c.arc(x, y, 143, 0, 2 * math.pi); c.clip(); c.new_path(); c.move_to(x - 120, y + 170); c.curve_to(x - 110, y + 90, x - 50, y + 76, x, y + 76); c.curve_to(x + 50, y + 76, x + 110, y + 90, x + 120, y + 170); c.close_path(); fill_stroke(c, rgb('6FE7D8'), 10); c.arc(x, y - 6, r * 1.06, 0, 2 * math.pi); fill_stroke(c, rgb('4A2B2A'), 10); c.arc(x, y + 6, r * .84, 0, 2 * math.pi); fill_stroke(c, rgb('C98A66'), 10); tk = talk_amt(disp, t); [(c.arc(x + k * 28, y - 2, 9, 0, 2 * math.pi), fillc(c, INK)) for k in (-1, 1)]
        if tk > .08: oval(c, x, y + 44, 15, 4 + 13 * tk); fillc(c, INK)
        else: c.new_path(); c.arc(x, y + 32, 18, .4, 2.7); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        c.new_path(); c.arc(x, y - 4, r * 1.04, math.pi * 1.02, math.pi * 1.98); c.set_source_rgb(*INK); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(*SUN); c.set_line_width(11); c.stroke(); rr(c, x - 112, y - 22, 34, 60, 14); fill_stroke(c, SUN, 9); line(c, [(x - 92, y + 40), (x - 50, y + 62), (x - 26, y + 58)], 9, INK); c.restore(); c.arc(x, y, 150, 0, 2 * math.pi); c.set_source_rgb(*PAPER); c.set_line_width(14); c.stroke()
    vignette(c, .42)

# ---------------- light ----------------
def s_black(c, t, u, d):
    """Nothing to see. Somewhere, a bump."""
    b = shake(t, STARTS[SHOT_I['s_black']] + .72, 16)
    with Cam(c, 1.04, CX, 840, b):
        hallway(c, t); coats(c, 0, 830, 430); wash(c, DK, .74); x = lerp(300, 560, ease(ramp(u, .1, .72))) - 30 * ease(ramp(u, .74, .84)); glow(c, x, 880, 420, rgb('AFC0FF'), .16); bust(c, x, 880, 170, t, hands=((-.2, 1.15), (1.6, 1.0)) if u < .74 else ((-1, 2.6), (.6, -.5)), bends=(1, -1), mood='scared' if u < .74 else 'shock', look=(1.1, 0), halo=False); c.save(); wash(c, DK, .34); c.restore()
        if u > .72: [line(c, [(x + 190 + math.cos(a) * 60, 760 + math.sin(a) * 60), (x + 190 + math.cos(a) * 120, 760 + math.sin(a) * 120)], 14, SUN, max(0, 1 - (u - .72) * 2.2)) for a in (-2.4, -1.6, -.8, 0)]
    vignette(c, .6)
def s_candle(c, t, u, d):
    """One candle, one curtain."""
    a = light.at(8) - STARTS[SHOT_I['s_candle']]; g = ease(ramp(u, .5, a + .05)); out_ = ease(ramp(u, a + .16, a + .3)); tall = 1 + 1.5 * g; f = 1 - out_
    with Cam(c, 1.03 + .05 * u / d, CX, 860, shake(t, STARTS[SHOT_I['s_candle']] + a + .08, 14)):
        hallway(c, t, round(.24 * f, 1)); wash(c, DK, .30 * (1 - f)); glow(c, 520, 700, 900, rgb('FF9A3A'), .34 * f * (.6 + g)); sx = 18 * math.sin(t * 2)
        c.new_path(); c.move_to(620, -60); c.line_to(1200, -60); c.line_to(1200, 1240); c.line_to(700, 1240); c.curve_to(640 + sx, 1000, 700 - sx, 500, 620, -60); c.close_path(); fill_stroke(c, mix(DK, rgb('C9A6E8'), .40 + .4 * f), 22); [line(c, [(720 + 110 * i, -60), (740 + 110 * i + sx * .3, 1230)], 9, INK, .35) for i in range(4)]
        if g > .1 and f > .02: [(c.new_path(), c.move_to(xx - w_, yy), c.curve_to(xx - w_ * 1.1, yy - h_ * .4, xx - w_ * .3, yy - h_ * .7, xx + 8 * math.sin(t * 11 + xx), yy - h_), c.curve_to(xx + w_ * .5, yy - h_ * .6, xx + w_ * 1.1, yy - h_ * .3, xx + w_, yy), c.close_path(), fillc(c, col, f)) for i, (xx, yy) in enumerate(((672, 760), (716, 620), (760, 800), (690, 480))) for kk, col in ((1, EMBER), (.6, SUN)) for w_, h_ in ((46 * g * kk, 210 * g * kk * (1 + .12 * math.sin(t * 13 + i))),)]
        box(c, 200, 1080, 620, 46, 12, _c('9A6240', .5 + .3 * f), 18); candle8(c, 500, 1084, 380, t, f, tall); cross(c, 520, 800, 210, u - a - .12)
        if out_ > .3: [puff(c, 500 + 20 * math.sin(v * 8 + i), 760 - 260 * v, 16 + 44 * v, (.8, .84, .95), .5 * (1 - v)) for i in range(4) for v in ((t * .8 + i / 4) % 1,)]
    redflash(c, u - a - .12); vignette(c, .52)
def s_drawer(c, t, u, d):
    """Where the flashlight should be."""
    a, b = light.at(12) - STARTS[SHOT_I['s_drawer']], light.at(16) - STARTS[SHOT_I['s_drawer']]; op = out_back(ramp(u, a - .06, a + .24), 1.1); st_ = 1 if u > a + .3 else 0; hy = lerp(1500, 940, ease(ramp(u, a + .22, a + .5))); q = out_back((u - b) / .24, 1.8); lift = ease(ramp(u, b - .05, b + .2))
    with Cam(c, 1.0 + .06 * u / d, CX, 820, shake(t, STARTS[SHOT_I['s_drawer']] + a + .14, 8)):
        drawer(c, t, clamp(op), stir=st_ * (1 - lift)); mitt(c, 690, hy - 130 * lift, .86, -.25)
        if lift > .02: toy_mouse(c, 540, hy - 200 * lift - 60, 190, -.2 + .12 * math.sin(t * 16)); [line(c, [(540 + math.cos(r_) * 150, hy - 260 * lift + math.sin(r_) * 110), (540 + math.cos(r_) * 200, hy - 260 * lift + math.sin(r_) * 150)], 12, PAPER, lift) for r_ in (-2.5, -2.0, -1.1, -.6)]
        if u > b: text(c, '?', 860, 560, 260 * max(.02, q), SUN, stroke=24)
    vignette(c, .5)
def s_click(c, t, u, d):
    """Click. Click. Nothing, for now."""
    a = lamp_.at(5) - STARTS[SHOT_I['s_click']]; p = lambda x0: math.exp(-((u - x0) * 11) ** 2); pull = p(a + .10) + p(a + .52); q = out_back((u - a - .14) / .24, 1.8)
    with Cam(c, 1.90 + .08 * u / d, 930, 840, -390, 40):
        living(c, t, .03, lampx=930, lamp_on=0); soft(c, 930, 800, 300, 300, rgb('BFD0FF'), .20); mitt(c, 985, 948 + 26 * pull, .27, -.30)
        if u > a + .14:
            with Cam(c, max(.02, q), 1080, 640, rot=.08): rr(c, 1010, 602, 150, 74, 20); fill_stroke(c, rgb('39C46D'), 9); text(c, 'ON', 1085, 660, 58, PAPER)
    vignette(c, .58)
def s_will(c, t, u, d):
    """One day it will shine. The cat is not impressed."""
    k = ease(ramp(u, .1, .6)); pl = .5 + .5 * math.sin(t * 6)
    with Cam(c, 1.14 + .10 * ease(u / d), 760, 860, -90):
        living(c, t, .03, him=None, cat=lambda c: cat_sit(c, 600, 1082, 330, t, lit=.30, eyes=.9, look=(-.6, -.1), slit=.30, blink=1 if .9 < u < 1.0 else 0), lamp_on=0); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(12): a = -math.pi * (i + .5) / 12 - .0; r0, r1 = 150, 150 + 70 * k * (.8 + .3 * pl * (i % 2)); line(c, [(950 + math.cos(a) * r0, 760 + math.sin(a) * r0), (950 + math.cos(a) * r1, 760 + math.sin(a) * r1)], 11, SUN, .75 * k)
    vignette(c, .55)

# ---------------- midnight ----------------
_top = {}
def s_round(c, t, u, d):
    """From above: once around the house."""
    if 'r' not in _top:
        s, q = surface(1500, 2300); lgrad(q, 0, 0, 0, 2300, ((0, '2B3A72', 1), (1, '3E5090', 1))); q.paint(); R = random.Random(6); [soft(q, R.uniform(0, 1500), R.uniform(0, 2300), R.uniform(120, 360), R.uniform(40, 120), (1, 1, 1), R.uniform(.03, .09), R.uniform(0, 3)) for _ in range(50)]; q.rectangle(0, 1450, 1500, 230); fillc(q, '24305E'); [line(q, [(i * 150, 1565), (i * 150 + 80, 1565)], 12, (1, 1, 1), .25) for i in range(11)]
        for i, nm in enumerate(('14', '16', '18')):
            x = 330 + i * 420; soft(q, x + 40, 980, 230, 420, (.02, .02, .10), .6)
            for sd, col in ((-1, 'C9D6FF'), (1, '9FB0E8')): poly(q, [(x, 620), (x + sd * 160, 620), (x + sd * 160, 1260), (x, 1260)]); q.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(q, rgb(col), 15)
            line(q, [(x, 606), (x, 1274)], 24, INK); line(q, [(x, 612), (x, 1268)], 9, (1, 1, 1)); rr(q, x + 70, 760, 56, 56, 8); fill_stroke(q, rgb('5A6188'), 12); rr(q, x - 120, 1262, 90, 26, 6); fill_stroke(q, rgb('8FA0DA'), 10); rr(q, x - 45, 592, 90, 26, 6); fill_stroke(q, rgb('8FA0DA'), 10)
        _top['r'] = s
    P = [(665, 1330), (770, 1345), (955, 1330), (960, 1000), (958, 640), (900, 545), (760, 535)]; v = ease(ramp(u, .08, d - .5)) * (len(P) - 1)
    def at(v): j = min(len(P) - 2, int(v)); return lerp(P[j][0], P[j + 1][0], v - j), lerp(P[j][1], P[j + 1][1], v - j), math.atan2(P[j + 1][1] - P[j][1], P[j + 1][0] - P[j][0])
    with Cam(c, 1.04 + .06 * u / d, CX, 880):
        blit(c, _top['r'], -210, -100); c.save(); c.translate(-210, -100); n = 44
        for i in range(n):
            w = i / n * (len(P) - 1)
            if w < v: x, y, a = at(w); sd = 1 if i % 2 else -1; oval(c, x - math.sin(a) * 12 * sd, y + math.cos(a) * 12 * sd, 13, 8, a); fillc(c, (.08, .11, .30), .85)
        x, y, a = at(v); soft(c, x + 14, y + 18, 70, 60, (0, 0, .05), .6); c.save(); c.translate(x, y); c.rotate(a + .12 * math.sin(t * 13)); oval(c, 0, 0, 34, 56); fill_stroke(c, DK, 9); [(poly(c, [(-8, k * 24), (4, k * 60), (16, k * 24)]), fillc(c, DK)) for k in (-1, 1)]; c.arc(4, 0, 29, 0, 2 * math.pi); fill_stroke(c, mix(DK, (.4, .5, .8), .25), 7); c.restore(); c.restore()
        for lab, x, y, t0 in (('FRONT', 300, 1120, 0), ('BACK', 330, 470, mid_.at(5) - STARTS[SHOT_I['s_round']])):
            if u >= t0: q = out_back((u - t0) / .22, 1.7); rr(c, x - 120 * q, y - 48 * q, 240 * q, 92 * q, 24); fill_stroke(c, PAPER if lab == 'FRONT' else EMBER, 13); text(c, lab, x, y + 28 * q, 76 * max(.02, q), INK if lab == 'FRONT' else PAPER)
        flakes(c, t, 1, .5, .7, near=False)
    vignette(c, .5)
def s_tag(c, t, u, d):
    """The name is on the collar."""
    e = ease(ramp(u, .05, .25)); a = mid_.at(11) - STARTS[SHOT_I['s_tag']]; z = 1.0 + .34 * ease(ramp(u, a - .1, d))
    with Cam(c, z, 540, 1010):
        living(c, t, .05, lamp_on=0, win=False); wash(c, DK, .45); soft(c, 540, 860, 560, 560, rgb('BFD0FF'), .22); cat_head(c, 540, 730, 270, look=(1.2 * e, -.1), lit=.62, eyes=.35, ear=1.6 * math.sin(t * 16) * (1 - e) + e, slit=lerp(.35, .75, e)); c.new_path(); c.move_to(300, 930); c.curve_to(380, 1040, 700, 1040, 780, 930); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*INK); c.set_line_width(94); c.stroke_preserve(); c.set_source_rgb(*TEAL); c.set_line_width(58); c.stroke()
        c.save(); c.translate(540, 1010); c.rotate(.10 * math.sin(t * 5) * (1 - .6 * e)); c.arc(0, 26, 26, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke(); rr(c, -190, 48, 380, 142, 66); fill_stroke(c, SUN, 18); text(c, 'WAFFLES', 0, 148, 88, INK); c.restore()
    vignette(c, .5)
def kitchen_door(c, t, shape=None, flap=0.0):
    """The back door: a tall pane, tiles, and a flap for a cat."""
    c.set_source_rgb(*_c('E9E2D2', .30)); c.paint(); [line(c, [(i * 120, -60), (i * 120, 1240)], 7, INK, .35) for i in range(10)]; [line(c, [(-60, i * 120 - 20), (W + 60, i * 120 - 20)], 7, INK, .35) for i in range(12)]; c.rectangle(-60, 1230, W + 120, 900)
    c.set_source_rgb(*_c('5A6E9A', .30)); c.fill(); [(poly(c, [(i * 240 - 100, 1230), (i * 240 + 20, 1230), (i * 330 - 180, H + 60), (i * 330 - 345, H + 60)]), fillc(c, (.05, .07, .18), .45)) for i in range(7)]; line(c, [(-60, 1230), (W + 60, 1230)], 18, INK)
    box(c, 250, 250, 580, 984, 10, _c('FBF3E3', .42), 20); box(c, 296, 296, 488, 934, 8, _c('B8503C', .46), 18); c.save(); rr(c, 340, 344, 400, 560, 14); c.clip(); lgrad(c, 0, 344, 0, 904, ((0, '2C3E74', 1), (1, '8FA6E0', 1))); c.paint(); flakes(c, t, 1, 1.2, .6, near=False)
    if shape: shape(c)
    c.restore(); rr(c, 340, 344, 400, 560, 14); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke(); rr(c, 430, 970, 220, 236, 20); fill_stroke(c, _c('FBF3E3', .5), 16); c.save(); c.translate(540, 994); c.scale(1, 1 - .35 * abs(flap)); rr(c, -84, 0, 168, 186, 12); fill_stroke(c, mix(rgb('3A4A86'), rgb('BFD0FF'), .3 + .3 * abs(flap)), 12); c.restore(); c.arc(730, 1010, 22, 0, 2 * math.pi); fill_stroke(c, _c(SUN, .6), 12)
def s_waffles(c, t, u, d):
    """The cat goes to him."""
    tk = talk_amt(cat_, t); w = ramp(u, .1, 1.25); x = lerp(-120, 560, w); there = u > 1.25; m = ease(ramp(t, cat_.t1 + .06, cat_.t1 + .16)) * (1 - ease(ramp(t, cat_.t1 + .42, cat_.t1 + .54)))
    with Cam(c, 1.02 + .08 * ease(u / d), 540, 960):
        kitchen_door(c, t, lambda c: man(c, 540, 1270, 830, (.05, .07, .18), t, arm=(.07, -.15 + .03 * math.sin(t * 12)), arml=(-.07, -.15 - .03 * math.sin(t * 12)), hair_up=1, glint=.9, shiver=.5 * (tk > 0)), flap=.25 * math.sin(t * 9) * (tk > 0))
        if not there: cat_walk(c, x, 1330, 360, t * 10, 1, .56, .35, 1, .6)
        else: cat_sit(c, 548, 1336, 360, t, lit=.56, eyes=.25, mouth=.9 * m, look=(0, -1.0), wag=1.4, blink=1 if m > .5 else 0)
        head(c, 930, 1250 - 40 * ease(ramp(u, .3, .6)), 150, mood='shock' if t > cat_.at(1) else 'scared', look=(-1.2, .3 if there else -.2), tilt=-.10)
        if tk > 0: [(c.new_path(), c.arc(540, 520, 230 + 60 * i + 40 * ((t * 3) % 1), -.5, .5), c.set_source_rgba(.61, .78, 1, .55), c.set_line_width(12), c.stroke(), c.arc(540, 520, 230 + 60 * i + 40 * ((t * 3) % 1), math.pi - .5, math.pi + .5), c.stroke()) for i in (0, 1)]
    vignette(c, .5)

# ---------------- three o'clock ----------------
def couch_him(c, t, x=320, y=880, r=126, **k): kw = dict(mood='tired', look=(0, 0), hands=((-.9, 2.6), (.9, 2.6))); kw.update(k); bust(c, x, y, r, t, **kw)
def s_ring(c, t, u, d):
    """It lights up the whole room."""
    v = 7 * math.sin(t * 70) * (1 if (t * 1.6) % 1 < .55 else 0); p = .5 + .5 * math.sin(t * 9)
    with Cam(c, 1.0 + .07 * u / d, CX, 840):
        living(c, t, .05, lamp_on=0, him=lambda c: couch_him(c, t, mood='shock' if u > .45 else 'tired', look=(.9, .6), blink=0 if u > .3 else 1), cat=lambda c: cat_sit(c, 640, 1082, 310, t, lit=.40, eyes=.4, look=(-.2, .5))); wash(c, DK, .30); soft(c, 840, 930, 620, 560, rgb('BFD6FF'), .34 + .12 * p)
        def scr(c): lgrad(c, 0, -526, 0, 526, ((0, '16365C', 1), (1, '0B1A33', 1))); c.paint(); text(c, '911', 0, -170, 210, PAPER); text(c, 'DISPATCH', 0, -70, 86, rgb('6FE7D8')); [(c.arc(0, 60, 60 + 90 * w_, 0, 2 * math.pi), c.set_source_rgba(.44, .91, .85, .8 * (1 - w_)), c.set_line_width(10), c.stroke()) for w_ in ((t * 1.2) % 1, (t * 1.2 + .5) % 1)]; [(c.arc(k_ * 140, 330, 72, 0, 2 * math.pi), fillc(c, col)) for k_, col in ((-1, 'F0283C'), (1, '39C46D'))]
        phone(c, 868 + v, 930, .56, .08 + v * .003, scr)
    vignette(c, .5)
def s_talk(c, t, u, d):
    """Listening."""
    with Cam(c, 1.06 + .10 * ease(u / d), CX, 860):
        living(c, t, .04, lamp_on=0); wash(c, DK, .52); x, y, r = 500, 880, 220; soft(c, x + 260, y + 40, 520, 520, rgb('BFD6FF'), .34); bust(c, x, y, r, t, hands=((-1.0, 2.8), (1.24, .62)), bends=(1, -1), front=(True, False), mood='calm', look=(.9, -.2)); c.save(); c.translate(x + r * 1.06, y + r * .26); c.rotate(.12); rr(c, -r * .18, -r * .62, r * .36, r * 1.24, r * .12); fill_stroke(c, rgb('2B2F5C'), 15); c.restore(); c.arc(x + r * 1.28, y + r * .42, r * .29, 0, 2 * math.pi); fill_stroke(c, EMBER, 19)
    vignette(c, .55)
def s_search(c, t, u, d):
    """The same room. Not the same things."""
    k = ease(u / d); a = empty.at(7) - STARTS[SHOT_I['s_search']]; bx = lerp(760, 540, ease(ramp(u, 0, .42))) if u < a - .30 else lerp(540, 430, ease(ramp(u, a - .30, a + .10))); by = lerp(420, 700, ease(ramp(u, 0, .42))) if u < a - .30 else lerp(700, 970, ease(ramp(u, a - .30, a + .10)))
    with Cam(c, 1.02 + .05 * k, CX, 860, 5 * noise(t * 2.2), 4 * noise(t * 2.7 + 2)):
        living(c, t, .72, own=True, lamp_on=0); spot(c, bx, by, 360, dark=.90, soft=.30, col=(.012, .016, .055), warm=.16)
        hx, hy = lerp(860, 800, k), 1500; ang = math.atan2(by - hy, bx - hx); poly(c, [(hx + math.cos(ang + 1.57) * 30, hy + math.sin(ang + 1.57) * 30), (hx - math.cos(ang + 1.57) * 30, hy - math.sin(ang + 1.57) * 30), (bx - math.cos(ang + 1.57) * 300, by - math.sin(ang + 1.57) * 300), (bx + math.cos(ang + 1.57) * 300, by + math.sin(ang + 1.57) * 300)]); fillc(c, (1, .96, .80), .07)
        c.save(); c.translate(hx, hy); c.rotate(ang + math.pi / 2); rr(c, -48, -150, 96, 250, 26); fill_stroke(c, rgb('20223C'), 17); rr(c, -62, -190, 124, 60, 16); fill_stroke(c, rgb('FFF3C0'), 15); c.arc(0, 40, 92, 0, 2 * math.pi); fill_stroke(c, rgb('2A2D52'), 19); rr(c, -96, 110, 192, 900, 40); fill_stroke(c, rgb('2F4C9A'), 21); c.restore()
    vignette(c, .52)
def s_couch(c, t, u, d):
    """He is right here."""
    z = ease(ramp(u, .2, d)); lk = ease(ramp(u, 1.35, 1.55)); sw = -.9 * ease(ramp(u, .5, .7)) * (1 - ease(ramp(u, .95, 1.1)))
    with Cam(c, 1.02 + .20 * z, 480, 880):
        living(c, t, .05, lamp_on=0, him=lambda c: couch_him(c, t, mood='scared' if u < 1.2 else 'shock', look=(sw + 1.4 * lk, 0), blink=1 if .30 < u < .38 else 0), cat=lambda c: cat_sit(c, 640, 1082, 320, t, lit=.42, eyes=.45, look=(-1.3 * lk, 0), wag=.4, blink=1 if 1.0 < u < 1.09 else 0)); soft(c, 330, 900, 360, 360, rgb('CFE0FF'), .14)
    vignette(c, .60)

# ---------------- morning ----------------
def s_lampon(c, t, u, d):
    """It blinks twice, then it stays."""
    a = sun.at(3) - .06; v = t - a; k = 0 if v < 0 else (.8 if v < .07 else 0 if v < .15 else .9 if v < .22 else .1 if v < .30 else 1.0); dw = ease(ramp(u, 0, 1.0))
    with Cam(c, 1.42 - .10 * ease(ramp(u, .5, d)), 860, 900): living(c, t, k * .92, dawn=.30 * dw, lamp_on=k, frames=True, cat=lambda c: cat_sit(c, 640, 1082, 330, t, lit=lerp(.45, 1, k), eyes=.4 * (1 - k), blink=1 if k > .5 and v < .5 else 0, look=(.9, -.2), slit=lerp(.5, .16, k)))
    wash(c, (1, .9, .65), .30 * (1 - (v - .30) / .2)) if .30 < v < .50 else None; vignette(c, lerp(.55, .30, k))
def s_wall(c, t, u, d):
    """One after the other after the other."""
    k = ease(u / d)
    with Cam(c, 1.62, 540, 470, lerp(330, -330, k), 210):
        living(c, t, 1.0, dawn=.3)
    head(c, 540, 1600 + 8 * math.sin(t * 3), 190, face=False, halo=False, tilt=lerp(-.12, .12, k)); vignette(c, .30)
def s_every(c, t, u, d):
    n = min(2, int(u / d * 3)); v = (u / d * 3) - n; kind = ('bday', 'beach', 'head')[n]; z = 1.10 - .10 * out_cubic(v * 3); c.set_source_rgb(*rgb('5E9A86')); c.paint(); [(c.rectangle(i * 100, -60, 50, H + 120), fillc(c, (0, .1, .08), .16)) for i in range(11)]; glow(c, 900, 900, 1000, SUN_L, .35); w, h = ((880, 700), (900, 700), (720, 830))[n]
    with Cam(c, z, CX, 740, rot=(-.03, .025, -.02)[n]): photo(c, 540 - w / 2, 740 - h / 2, w, h, kind, t, 1.0, True)
    wash(c, (1, 1, 1), .45 * max(0, 1 - v * d / 3 / .09)); vignette(c, .30)
def s_not(c, t, u, d):
    """The man at the door, his cat, his house. And one face that does not belong."""
    c.set_source_rgb(*rgb('5E9A86')); c.paint(); [(c.rectangle(i * 100, -60, 50, H + 120), fillc(c, (0, .1, .08), .16)) for i in range(11)]; glow(c, 900, 900, 1000, SUN_L, .35)
    with Cam(c, 1.02 + .05 * u / d, CX, 720): photo(c, 150, 330, 780, 830, 'house', t, 1.0, True)
    head(c, 270, lerp(1960, 1600, out_back(ramp(u, .05, .35), 1.2)), 190, mood='shock' if u > .5 else 'calm', look=(.6, -1.3), halo=False); cat_head(c, 830, 1600, 180, look=(-1.0, -.1), smug=.9, lit=1, blink=1 if .8 < u < .9 else 0)
    vignette(c, .30)
def s_rewind(c, t, u, d):
    """The clues, backwards."""
    T = (empty.at(4) + .9, mid_.at(12) + .1, light.at(16) + .3, nine.at(8) + .1, call.at(14) + .5); n = min(len(T) - 1, int(u / d * len(T))); v = u / d * len(T) - n; tt_ = T[n] - .35 * v; sg = SUNNY[0]; SUNNY[0] = 0.0; i = max(j for j in range(len(SHOTS)) if STARTS[j] <= tt_ + 1e-6); SHOTS[i][1](c, tt_, tt_ - STARTS[i], STARTS[i + 1] - STARTS[i]); SUNNY[0] = sg
    R = random.Random(int(t * 30)); wash(c, (.7, .8, 1), .10); [(c.rectangle(0, y, W, R.uniform(4, 30)), fillc(c, (1, 1, 1), R.uniform(.08, .30))) for y in [R.uniform(0, H) for _ in range(8)]]; [(c.rectangle(0, i * 8, W, 3), fillc(c, (0, 0, .05), .16)) for i in range(H // 8)]
    b = .75 + .25 * math.sin(t * 16); rr(c, 330, 1470, 420, 210, 60); c.set_source_rgba(*INK, .82); c.fill(); [(poly(c, [(x + 76, 1520), (x + 76, 1630), (x - 30, 1575)]), fillc(c, SUN, b)) for x in (470, 600)]; vignette(c, .45)
def s_end(c, t, u, d):
    """Two houses that look the same."""
    a = end.at(5) - STARTS[SHOT_I['s_end']]; z = ease(ramp(u, .0, 1.05)); p14, p16 = ease(ramp(u, a + .05, a + .40)), ease(ramp(u, a + .62, a + 1.0)); k = knk(t); walk = ramp(u, .3, d - 1.15); mx = lerp(410, 606, ease(walk)); there = u > d - 1.15; sx = 2.55
    with Cam(c, lerp(sx, 1.0, z), lerp(958, 540, z), lerp(960, 900, z), lerp(-418, 0, z) + 6 * k, lerp(-60, 0, z)):
        blit(c, street_bg('dawn'), -160, 0); glow(c, 180, 760, 700, SUN_L, .55); [(poly(c, [(180, 760), (180 + 1700 * math.cos(q), 760 + 1700 * math.sin(q)), (180 + 1700 * math.cos(q + .14), 760 + 1700 * math.sin(q + .14))]), fillc(c, SUN_L, .08)) for q in [i * math.pi / 9 + t * .04 for i in range(18)]]
        def who(c, x, y, w, h): head(c, x - w * .16, y + h * .24, w * .30, mood='shock', look=(-1.0, .5) if u > 1.0 else (0, .1), halo=False); cat_head(c, x + w * .27, y + h * .26, w * .20, look=(-.6, .4), smug=.5)
        rowhouse(c, 265, 1130, 520, t, 0, 1, '14', p14, .95, inside=lambda c: (c.set_source_rgb(*rgb('3A2A48')), c.paint())); rowhouse(c, 811, 1130, 520, t, 0, 1, '16', p16, 0, who)
        for x0, pp in ((265, p14), (811, p16)):
            if 0 < pp < 1: [puff(c, x0 + (i - 2) * 14, 790 + 330 * pp + 10 * i, 12, (1, 1, 1), .8 * (1 - pp)) for i in range(5)]
        police_car(c, 300, 1672, 470, t); officer(c, lerp(300, 486, ease(ramp(u, .35, d - 1.0))), 1236, 292, t, look=(.6, 0), face=1, arm=(.12, .17))
        man(c, mx, 1184, 262, None, t, arm=(.20 + .03 * fist(t), -.13 - .02 * fist(t)) if there else (.06, .20), arml=(-.05, .24), mood='mad' if there else 'calm', step=t * 11 if not there else None, look=(1.2, -.3), lit=1, facing=1 if there else 0)
        if k and there: [line(c, [(704 + math.cos(q) * 30, 966 + math.sin(q) * 30), (704 + math.cos(q) * 58, 966 + math.sin(q) * 58)], 9, INK, fist(t)) for q in (-2.2, -1.57, -.9)]
    vignette(c, .26)

SHOTS = [(0, s_dark), (K0 - .06, s_cut), (hook.at(9) - .06, s_knob), (call.t0 - .08, s_run), (call.at(7) - .06, s_slip), (call.at(12) - .06, s_lucky), (live.t0 - .44, s_live), (sure.t0 - .06, s_sure), (title.t0 - .06, s_title), (q1.t0 - .06, s_peep), (q1.at(9) - .08, s_choice), (a1.at(3) - .06, s_try), (a1.at(9) - .06, s_crowd), (a1.at(13) - .06, s_dial),
         (nine.t0 - .06, s_addr), (disp.t0 - .06, s_map), (light.t0 - .06, s_black), (light.at(4) - .06, s_candle), (light.at(9) - .06, s_drawer), (lamp_.t0 - .06, s_click), (lamp_.at(7) - .06, s_will), (mid_.t0 - .08, s_round), (mid_.at(7) - .06, s_tag), (cat_.t0 - .08, s_waffles), (ring.t0 - .08, s_ring), (empty.t0 - .06, s_talk), (empty.at(4) - .06, s_search), (couch.t0 - .12, s_couch),
         (sun.t0 - .08, s_lampon), (sun.at(5) - .06, s_wall), (sun.at(12) - .06, s_every), (sun.at(18) - .12, s_not), (end.t0 - .06, s_rewind), (end.at(4) - .10, s_end)]
STARTS = [a for a, _ in SHOTS] + [TOTAL]; SHOT_I = {f.__name__: i for i, (_, f) in enumerate(SHOTS)}

def draw(c, t):
    c.set_source_rgb(*rgb('0A0E22')); c.paint(); SUNNY[0] = ease(ramp(t, sun.at(3), sun.at(4) + .5))
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i])
    if f is not s_title: night_clock(c, minute(t), M0, M1, 1.0, math.exp(-((t - sun.t0 - .2) * 2.2) ** 2) * 1.4)
    draw_caption(c, CH, t, hide=('title',))
    if sun.t0 - .08 <= t < sun.t0 + .08: wash(c, (1, .97, .86), .45 * (1 - (t - sun.t0 + .08) / .16))

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/ep09_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
